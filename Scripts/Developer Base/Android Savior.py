#!/usr/bin/env python3
"""Android Savior v0.5: portable backups and encrypted backup workflows."""
import io
import argparse, datetime, hashlib, json, os, re, shlex, shutil, stat, subprocess, sys, tempfile, zipfile
from pathlib import Path, PurePosixPath

FORMAT = "android-savior"
LIMIT = 16 * 1024**3
CHUNK = 1024 * 1024
PKG = re.compile(r"[A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)+\Z")

def command(args, root=False):
    return ["su", "-c", shlex.join(args)] if root else args

def run(args, root=False):
    return subprocess.check_output(command(args, root), stderr=subprocess.DEVNULL, text=True, timeout=30)

def safe_name(name):
    p = PurePosixPath(name)
    if not name or "\\" in name or "\x00" in name or p.is_absolute() or any(x in ("", ".", "..") for x in name.split("/")):
        raise ValueError("Unsafe path: " + name)
    return p

def backup(out, sources, apks=False, root=False):
    out = Path(out).expanduser().resolve()
    if out.exists():
        raise FileExistsError(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    roots = [Path(x).expanduser().resolve(strict=True) for x in sources]
    if any(out == p or (p.is_dir() and out.is_relative_to(p)) for p in roots):
        raise ValueError("Choose a destination outside the selected source folders")
    if root and run(["id", "-u"], True).strip() != "0":
        raise RuntimeError("Root permission was not granted")
    manifest = {"format": FORMAT, "version": 1, "created": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                "mode": "root-assisted" if root else "portable", "entries": [], "warnings": []}
    tmp = out.with_name(out.name + ".partial")
    total = 0
    used = set()
    def add(z, name, stream):
        nonlocal total
        safe_name(name)
        if name in used:
            raise ValueError("Duplicate archive entry " + name)
        used.add(name)
        h = hashlib.sha256(); size = 0
        with z.open(name, "w", force_zip64=True) as dst:
            while True:
                block = stream.read(CHUNK)
                if not block: break
                total += len(block); size += len(block)
                if total > LIMIT: raise ValueError("Backup exceeds 16 GiB limit")
                h.update(block); dst.write(block)
        manifest["entries"].append({"path": name, "size": size, "sha256": h.hexdigest()})
    def add_file(z, p, name):
        if p.is_symlink() or not p.is_file(): return
        with p.open("rb") as f: add(z, name, f)
    def walk_error(exc): raise exc
    try:
        # Exclusive creation prevents accidental replacement of an existing partial file.
        with tmp.open("xb") as raw, zipfile.ZipFile(raw, "w", zipfile.ZIP_DEFLATED, compresslevel=3, allowZip64=True) as z:
            for index, p in enumerate(roots):
                prefix = "files/" + str(index) + "/" + p.name
                if p.is_file(): add_file(z, p, prefix)
                elif p.is_dir():
                    for base, dirs, files in os.walk(p, followlinks=False, onerror=walk_error):
                        dirs[:] = [d for d in dirs if not (Path(base)/d).is_symlink()]
                        for name in sorted(files):
                            f = Path(base)/name
                            add_file(z, f, prefix + "/" + f.relative_to(p).as_posix())
            if apks:
                packages = sorted(set(x.removeprefix("package:").strip() for x in run(["pm","list","packages","-3"], root).splitlines()))
                manifest["packages"] = [p for p in packages if PKG.fullmatch(p)]
                for package in manifest["packages"]:
                    for i, line in enumerate(run(["pm","path",package], root).splitlines()):
                        if not line.startswith("package:"): continue
                        path = line[8:].strip()
                        if not path.startswith("/data/app/") or not path.endswith(".apk"):
                            manifest["warnings"].append("Unsupported APK location: " + package); continue
                        name = "apks/" + package + "/" + str(i) + "-" + Path(path).name
                        if root:
                            proc = subprocess.Popen(command(["cat",path], True), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
                            try:
                                with proc.stdout as f: add(z,name,f)
                                if proc.wait() != 0: raise OSError("APK read failed: " + package)
                            finally:
                                if proc.poll() is None: proc.kill(); proc.wait()
                        else:
                            add_file(z, Path(path), name)
                if not manifest["packages"]: manifest["warnings"].append("No visible user packages; Android package visibility may restrict Termux.")
            if root:
                try:
                    manifest["magisk_module_names"] = [x for x in run(["ls","-1","/data/adb/modules"], True).splitlines() if re.fullmatch(r"[A-Za-z0-9_.-]+",x)]
                except (OSError,subprocess.SubprocessError): manifest["warnings"].append("Module inventory unavailable")
            if root:
                # Expansion assets live outside private app data. Keep each package's
                # standard OBB filename so games can recognize it after migration.
                obb_root = "/storage/emulated/0/Android/obb"
                try:
                    paths = run(["find", obb_root, "-type", "f", "-name", "*.obb"], True).splitlines()
                except (OSError, subprocess.SubprocessError):
                    paths = []
                    manifest["warnings"].append("Android OBB directory unavailable")
                for path in sorted(paths):
                    parts = Path(path).parts
                    if str(Path(path).parent.parent) != obb_root or not PKG.fullmatch(parts[-2]):
                        continue
                    if not re.fullmatch(r"(?:main|patch)\.[0-9]+\." + re.escape(parts[-2]) + r"\.obb", parts[-1]):
                        continue
                    with subprocess.Popen(command(["cat", path], True), stdout=subprocess.PIPE) as proc:
                        with proc.stdout as data:
                            add(z, "files/root/Android/obb/" + "/".join(parts[-2:]), data)
                        if proc.wait() != 0:
                            raise OSError("Expansion file read failed: " + path)
                report = json.dumps({"magisk_module_names": manifest.get("magisk_module_names", []),
                                     "packages": manifest.get("packages", []),
                                     "warnings": manifest["warnings"]}, indent=2).encode()
                add(z, "files/root/device-inventory.json", io.BytesIO(report))
            if not manifest["entries"]: raise ValueError("No accessible files were selected")
            z.writestr("manifest.json", json.dumps(manifest,ensure_ascii=False,indent=2))
        verify(tmp)
        # Never overwrite an existing backup.
        # Android shared storage often does not support hard links.
        try:
            os.link(tmp,out)
        except FileExistsError:
            raise
        except OSError:
            created = False
            try:
                with out.open("xb") as dst, tmp.open("rb") as src:
                    created = True
                    shutil.copyfileobj(src,dst,CHUNK)
                verify(out)
            except Exception:
                if created: out.unlink(missing_ok=True)
                raise
        tmp.unlink()
    except Exception:
        # Only clean up a file we created, not an earlier partial file.
        if 'raw' in locals(): tmp.unlink(missing_ok=True)
        raise
    print("Verified backup:", out, len(manifest["entries"]), "files")
    for w in manifest["warnings"]: print("Warning:",w)

def verify(archive):
    with zipfile.ZipFile(archive) as z:
        infos = z.infolist()
        names = [i.filename for i in infos]
        if len(set(names)) != len(names) or len(names) > 200000: raise ValueError("Duplicate or too many entries")
        for i in infos:
            safe_name(i.filename)
            if i.is_dir() or stat.S_ISLNK(i.external_attr >> 16): raise ValueError("Unexpected archive entry")
        meta = z.getinfo("manifest.json")
        if meta.file_size > 64*1024**2: raise ValueError("Manifest too large")
        m = json.loads(z.read(meta))
        if m["format"] != FORMAT or m["version"] != 1: raise ValueError("Unsupported backup")
        entries = m["entries"]
        expected = {e["path"] for e in entries}
        if len(expected)!=len(entries) or expected | {"manifest.json"} != set(names): raise ValueError("Manifest mismatch")
        if sum(z.getinfo(n).file_size for n in expected)>LIMIT: raise ValueError("Archive exceeds size limit")
        for e in entries:
            n=e["path"]
            if not n.startswith(("files/","apks/")): raise ValueError("Invalid entry category")
            if z.getinfo(n).file_size != e["size"]: raise ValueError("Size mismatch: "+n)
            h=hashlib.sha256()
            with z.open(n) as f:
                for block in iter(lambda:f.read(CHUNK),b""): h.update(block)
            if h.hexdigest()!=e["sha256"]: raise ValueError("Checksum mismatch: "+n)
        return m

def restore(archive, destination):
    m=verify(archive)
    dest=Path(destination).expanduser().resolve()
    if dest.exists(): raise FileExistsError("Choose a new, empty destination path")
    dest.mkdir(parents=True)
    try:
        with zipfile.ZipFile(archive) as z:
            for e in m["entries"]:
                target=dest.joinpath(*safe_name(e["path"]).parts)
                target.parent.mkdir(parents=True,exist_ok=True)
                with z.open(e["path"]) as src,target.open("xb") as out:
                    shutil.copyfileobj(src,out,CHUNK)
    except Exception:
        shutil.rmtree(dest)
        raise
    print("Restored to",dest,"; APKs are extracted, not automatically installed.")

def vault(source, destination, decrypt=False):
    """Encrypt or decrypt an explicitly user-selected export, never read account databases."""
    import getpass
    try:
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
        from cryptography.exceptions import InvalidTag
    except ImportError as e:
        raise RuntimeError("Install the cryptography Python package to use the vault") from e
    src = Path(source).expanduser().resolve(strict=True)
    dst = Path(destination).expanduser().resolve()
    if dst.exists(): raise FileExistsError(dst)
    max_size = 8 * 1024**2
    if src.stat().st_size > max_size + (48 if decrypt else 0):
        raise ValueError("Vault supports files up to 8 MiB")
    password = getpass.getpass("Vault passphrase (16–128 printable ASCII characters): ")
    if not 16 <= len(password) <= 128 or not all(32 <= ord(c) <= 126 for c in password):
        raise ValueError("Use 16–128 printable ASCII characters")
    if not decrypt and password != getpass.getpass("Confirm passphrase: "):
        raise ValueError("Passphrases do not match")
    with src.open("rb") as f: data = f.read(max_size + 49)
    if decrypt:
        if len(data) < 48 or len(data)>max_size+48 or data[:4] != b"ASV1":
            raise ValueError("Invalid Android Savior vault")
        header, payload = data[:32], data[32:]
        salt, nonce = header[4:20], header[20:32]
    else:
        if len(data)>max_size: raise ValueError("File too large")
        salt, nonce = os.urandom(16), os.urandom(12)
        header = b"ASV1" + salt + nonce
    key = hashlib.pbkdf2_hmac("sha256",password.encode("ascii"),salt,600000,32)
    try:
        result = AESGCM(key).decrypt(nonce,payload,header) if decrypt else header + AESGCM(key).encrypt(nonce,data,header)
    except InvalidTag as e:
        raise ValueError("Wrong passphrase or damaged vault") from e
    dst.parent.mkdir(parents=True,exist_ok=True)
    created = False
    try:
        with dst.open("xb") as f:
            created = True
            f.write(result)
            f.flush()
            os.fsync(f.fileno())
    except Exception:
        if created: dst.unlink(missing_ok=True)
        raise
    print("Vault decrypted — output is plaintext; import it and remove the plaintext copy." if decrypt else "Encrypted vault saved.")

def accounts():
    print("""Account migration (no root required):
1. Google Password Manager: https://passwords.google.com/
2. Official passwords/passkeys transfer: https://support.google.com/chrome/answer/13068232
3. Google Takeout: https://takeout.google.com/
4. Account recovery and security: https://myaccount.google.com/security
Use the official authenticated transfer. Do not select password CSVs, recovery codes,
tokens or private keys for the ordinary unencrypted backup. Keep credentials in an
encrypted password-manager vault, or encrypt a file you exported yourself with vault-encrypt. Reauthorize apps on the target device.
For private app data, use the app's supported export or a trusted root backup tool
such as Neo Backup, separately, after checking ROM compatibility.""")
    if shutil.which("termux-open-url"):
        subprocess.run(["termux-open-url","https://support.google.com/chrome/answer/13068232"],check=False)

class RootBackupError(RuntimeError):
    def __init__(self, folder, cause):
        super().__init__(f"Root-assisted backup failed: {cause}")
        self.folder = folder


def backup_set(directory, sources, apks, with_root):
    """Keep the portable copy usable even when su fails or is unavailable."""
    directory = Path(directory).expanduser().resolve()
    for source in sources:
        if directory.is_relative_to(Path(source).expanduser().resolve()):
            raise ValueError("Choose a backup directory outside the selected sources")
    directory.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix=datetime.datetime.now().strftime("%Y%m%d-%H%M%S-"), dir=directory))
    backup(folder / "portable.zip", sources, apks=apks)
    if with_root:
        try:
            backup(folder / "root-assisted.zip", [], apks=True, root=True)
        except (OSError, RuntimeError, ValueError, zipfile.BadZipFile, subprocess.SubprocessError) as failure:
            raise RootBackupError(folder, failure) from failure
    return folder


def workflow_backup_set(job, sources):
    try:
        folder = backup_set(job["directory"], sources, job.get("apks", False), job.get("root", False))
        return folder, None
    except RootBackupError as failure:
        print(f"Warning: {failure}. Uploading the verified portable backup.", file=sys.stderr)
        return failure.folder, failure


def git_workflow(job, sources):
    """Encrypt snapshots to an age recipient and push chunks to a private repo."""
    provider = job["provider"]
    repo = job["repository"]
    if not re.fullmatch(r"[a-zA-Z0-9_.-]+(?:/[a-zA-Z0-9_.-]+)+", repo) or any(
        p.startswith((".", "-")) for p in repo.split("/")
    ):
        raise ValueError("Invalid repository path")
    host = "github.com" if provider == "github" else "gitlab.com"
    if provider == "github":
        private = json.loads(run(["gh", "repo", "view", host + "/" + repo, "--json", "visibility"]))["visibility"]
    else:
        from urllib.parse import quote
        private = json.loads(run(["glab", "api", "--hostname", host, "projects/" + quote(repo, safe="")]))["visibility"]
    if private.lower() != "private":
        raise ValueError("Choose a private destination repository")
    recipient = job["age_recipient"]
    if not re.fullmatch(r"age1[0-9a-z]{58}", recipient):
        raise ValueError("Enter the public age recipient and keep its recovery key separately")
    folder, root_failure = workflow_backup_set(job, sources)
    url = "https://" + host + "/" + repo + ".git"
    with tempfile.TemporaryDirectory() as temporary:
        work = Path(temporary)
        def git(*args):
            subprocess.run(["git", "-C", str(work), *args], check=True)
        git("init", "--quiet")
        git("remote", "add", "origin", url)
        for archive in sorted(folder.glob("*.zip")):
            encrypted = folder / (archive.name + ".age")
            subprocess.run(["age", "-r", recipient, "-o", str(encrypted), str(archive)], check=True)
            with encrypted.open("rb") as stream:
                index = 0
                while chunk := stream.read(32 * 1024**2):
                    (work / f"{encrypted.name}.{index:05}").write_bytes(chunk)
                    index += 1
        git("add", "--all")
        git("-c", "user.name=Android Savior", "-c", "user.email=savior@localhost", "commit", "-qm", "Encrypted Android Savior snapshot")
        ref = "refs/heads/savior/" + folder.name
        git("push", "origin", "HEAD:" + ref)
        published = run(["git", "ls-remote", url, ref]).split()
        if not published or published[0] != run(["git", "-C", str(work), "rev-parse", "HEAD"]).strip():
            raise RuntimeError("Remote backup revision could not be verified")
        print("Verified encrypted snapshot:", url, ref)
    if root_failure is not None:
        raise root_failure


def cloud_workflow(config):
    """Run a repeatable backup and verify each transfer by downloading it."""
    with Path(config).expanduser().open() as stream:
        job = json.load(stream)
    sources = job["sources"]
    if not isinstance(sources, list) or not all(isinstance(s, str) for s in sources):
        raise ValueError("sources must be a list of paths")
    if job.get("provider") in ("github", "gitlab"):
        return git_workflow(job, sources)
    remote = job["remote"]
    if not isinstance(remote, str) or not re.fullmatch(r"[a-zA-Z0-9_][a-zA-Z0-9 _-]*:[a-zA-Z0-9_/-]*", remote):
        raise ValueError("Choose a named rclone crypt destination")
    name = remote.split(":", 1)[0]
    # listremotes --long reports backend types without printing remote secrets.
    remotes = run(["rclone", "listremotes", "--long"]).splitlines()
    if not any(line.split(":", 1)[0] == name and line.split(":", 1)[1].strip() == "crypt" for line in remotes if ":" in line):
        raise ValueError("Use rclone config to create a crypt remote wrapping Google Drive or Cloudflare R2")
    folder, root_failure = workflow_backup_set(job, sources)
    target = remote.rstrip("/") + ("" if remote.endswith(":") else "/") + folder.name
    subprocess.run(["rclone", "copy", "--immutable", str(folder), target], check=True)
    subprocess.run(["rclone", "check", "--download", str(folder), target], check=True)
    print("Cloud backup verified:", target)
    if root_failure is not None:
        raise root_failure


def combine(destination, archives):
    """Preserve each verified snapshot in a separate numbered directory."""
    if len(archives)<2:
        raise ValueError("Select at least two backups")
    with tempfile.TemporaryDirectory(prefix="savior-combine-") as work:
        for index, archive in enumerate(archives, 1):
            restore(archive, Path(work) / f"snapshot-{index:03d}")
        backup(destination, [work])
    return destination


def download(remote, destination):
    if not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*:[^\x00-\x1f]+[.]zip", remote):
        raise ValueError("Choose a remote ZIP, for example secure:folder/portable.zip")
    name, path = remote.split(":", 1)
    safe_name(path)
    remotes = run(["rclone","listremotes","--long"]).splitlines()
    if not any(row.partition(":")[0]==name and row.partition(":")[2].strip()=="crypt" for row in remotes):
        raise ValueError("Choose a configured rclone crypt remote")
    destination = Path(destination).expanduser().absolute()
    with tempfile.TemporaryDirectory(dir=destination.parent) as work:
        local = Path(work) / "download.zip"
        subprocess.run(["rclone","copyto",remote,str(local)],check=True)
        verify(local)
        os.link(local, destination)
    return destination


def launcher_backup(archive, destination=None):
    """Check a user-exported launcher ZIP. Never write into live app data."""
    mib = 1024**2
    roots = {"linux-vm-custom.img", "dedsec-os/loading-screen.json",
             ".offline_survival_project/user_state.json",
             ".offline_survival_project/user_state.previous.json"}
    with zipfile.ZipFile(Path(archive).expanduser()) as z:
        files = z.infolist()
        if len(files) > 12501 or len(set(z.namelist())) != len(files):
            raise ValueError("Duplicate or too many launcher entries")
        if "layout.json" not in z.namelist() or z.getinfo("layout.json").file_size > mib:
            raise ValueError("Missing or oversized layout.json")
        layout = json.loads(z.read("layout.json"))
        if (not isinstance(layout, dict) or layout.get("format") != "dedsec-launcher-layout"
                or layout.get("schema") not in (2, 3) or not isinstance(layout.get("preferences"), dict)
                or not isinstance(layout.get("icons"), dict) or not isinstance(layout.get("widgets", []), list)):
            raise ValueError("Unsupported launcher layout")
        if (layout.get("language") not in ("en","el","") or layout.get("launcher_icon") not in range(4)
                or len(layout["preferences"])>4000 or len(layout.get("widgets",[]))>6 or "widgets" not in layout
                or (layout["schema"]==3 and (not isinstance(layout.get("terminal_display"),dict)
                                              or len(layout["terminal_display"])>500))):
            raise ValueError("Invalid launcher settings")
        icons, built, total, images = set(), 0, 0, 0
        for item in files:
            name, size = item.filename, item.file_size
            path = safe_name(name)
            if (item.is_dir() or stat.S_ISLNK(item.external_attr >> 16) or item.flag_bits & 1
                    or any(ord(c)<32 or 127<=ord(c)<=159 for c in name)):
                raise ValueError("Invalid launcher entry")
            if name == "layout.json":
                continue
            if re.fullmatch(r"icons/[1-9][0-9]{0,2}\.img", name):
                icons.add(name)
                images += size
                if size > 8*mib or images > 64*mib or len(icons)>500:
                    raise ValueError("Launcher image limits exceeded")
                continue
            rel = name.removeprefix("built-in/")
            if (rel == name or len(rel)>900 or "__pycache__" in path.parts
                    or any(p.endswith((".bak", ".new")) for p in path.parts)
                    or not (rel in roots or rel.startswith("dedsec-os/workspace/")
                            or re.fullmatch(r"original_scripts/[a-z0-9_]+/(en|el)/.+", rel))):
                raise ValueError("Unexpected launcher path: "+repr(name))
            built += 1
            total += size
            if built>12000 or total>2048*mib or (rel=="linux-vm-custom.img" and size>128*mib) or (
                    rel=="dedsec-os/loading-screen.json" and size>48000):
                raise ValueError("Launcher data limits exceeded")
            if rel.startswith("original_scripts/smartnotes/"):
                leaf = path.name
                if leaf == ".private-notes-v1" and not 44<=size<=8*mib:
                    raise ValueError("Invalid private notebook size")
                if leaf == ".smart_notes.json" or leaf.startswith(".draft-"):
                    if size>8*mib or not isinstance(json.loads(z.read(item)), dict):
                        raise ValueError("Invalid Smart Notes data")
        if ((layout["schema"]==2 and built) or built!=layout.get("built_in_files",0) or any(not isinstance(v,str) for v in layout["icons"].values())
                or len(layout["icons"])!=len(icons) or set(layout["icons"].values())!=icons):
            raise ValueError("Launcher manifest mismatch")
        if z.testzip() is not None:
            raise ValueError("Launcher CRC failure")
        if destination is not None:
            dest = Path(destination).expanduser()
            dest.mkdir(mode=0o700,parents=True,exist_ok=False)
            try:
                for item in files:
                    target = dest.joinpath(*safe_name(item.filename).parts)
                    target.parent.mkdir(parents=True,exist_ok=True)
                    with z.open(item) as src, target.open("xb") as out:
                        shutil.copyfileobj(src,out,CHUNK)
            except BaseException:
                shutil.rmtree(dest)
                raise
        report = {"schema":layout["schema"], "icons":len(icons), "widgets":len(layout.get("widgets",[])),
                  "built_in_files":built,"built_in_bytes":total,"crc":"passed"}
        print(json.dumps(report))
        return report


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="action",required=True)
    b=sub.add_parser("backup"); b.add_argument("archive"); b.add_argument("sources",nargs="*"); b.add_argument("--apks",action="store_true"); b.add_argument("--root",action="store_true",help="Root-assisted APK and OBB export plus module inventory")
    b.add_argument("--launcher", metavar="LAYOUT_ZIP", help="Check and include an exported DedSec Launcher ZIP intact")
    layout=sub.add_parser("launcher", help="Check launcher ZIP structure and CRC, optionally extract a separate copy")
    layout.add_argument("archive")
    layout.add_argument("--extract", metavar="NEW_DIRECTORY", help="Write a private staging copy. Use Launcher Import to apply settings.")
    v=sub.add_parser("verify"); v.add_argument("archive")
    r=sub.add_parser("restore"); r.add_argument("archive"); r.add_argument("destination")
    save = sub.add_parser("create-workflow", help="Save a reusable device backup job")
    save.add_argument("config")
    save.add_argument("directory")
    save.add_argument("sources", nargs="+")
    save.add_argument("--provider", required=True, choices=["rclone", "github", "gitlab"])
    save.add_argument("--remote", help="Named encrypted rclone remote")
    save.add_argument("--repository", help="Private owner/repository")
    save.add_argument("--age-recipient", help="Public age encryption recipient")
    save.add_argument("--root", action="store_true")
    save.add_argument("--apks", action="store_true")
    group = sub.add_parser("backup-set", help="Create portable.zip and optionally root-assisted.zip")
    group.add_argument("directory")
    group.add_argument("sources", nargs="+")
    group.add_argument("--apks", action="store_true")
    group.add_argument("--root", action="store_true")
    sub.add_parser("cloud-connect", help="Configure Google Drive or Cloudflare R2 and a crypt remote using rclone")
    connect = sub.add_parser("git-connect", help="Sign in and configure Git HTTPS credentials with the provider CLI")
    connect.add_argument("provider", choices=["github", "gitlab"])
    workflow = sub.add_parser("workflow", help="Run a JSON backup job (directory, sources, apks, root, remote)")
    workflow.add_argument("config")
    sub.add_parser("accounts")
    for action in ("vault-encrypt","vault-decrypt"):
        q=sub.add_parser(action); q.add_argument("source"); q.add_argument("destination")
    combine_parser=sub.add_parser("combine")
    combine_parser.add_argument("destination")
    combine_parser.add_argument("archives",nargs="+")
    download_parser=sub.add_parser("download")
    download_parser.add_argument("remote")
    download_parser.add_argument("destination")
    a=parser.parse_args()
    if a.action=="launcher":
        return launcher_backup(a.archive,a.extract)
    if a.action=="combine":
        return combine(a.destination,a.archives)
    if a.action=="download":
        return download(a.remote,a.destination)
    if a.action=="backup":
        print("Local unencrypted ZIP. Select only ordinary files; do not include credentials.")
        if a.launcher:
            launcher_backup(a.launcher)
            a.sources.append(a.launcher)
        backup(a.archive,a.sources,a.apks,a.root)
    elif a.action=="create-workflow":
        if a.provider == "rclone" and not a.remote:
            parser.error("--remote is required for rclone")
        if a.provider != "rclone" and not (a.repository and a.age_recipient):
            parser.error("Git destinations require --repository and --age-recipient")
        job = {key: value for key, value in vars(a).items() if key not in ("action", "config") and value is not None}
        job["sources"] = [str(Path(p).expanduser().resolve(strict=True)) for p in job["sources"]]
        job["directory"] = str(Path(job["directory"]).expanduser().resolve())
        with Path(a.config).expanduser().open("x") as stream:
            json.dump(job, stream, indent=2)
        print("Saved workflow:", a.config)
    elif a.action=="backup-set":
        backup_set(a.directory, a.sources, a.apks, a.root)
    elif a.action=="cloud-connect":
        subprocess.run(["rclone", "config"], check=True)
    elif a.action=="git-connect":
        if a.provider=="github":
            subprocess.run(["gh","auth","login","--hostname","github.com","--git-protocol","https"],check=True)
            subprocess.run(["gh","auth","setup-git","--hostname","github.com"],check=True)
        else:
            subprocess.run(["glab","auth","login","--hostname","gitlab.com","--git-protocol","https"],check=True)
    elif a.action=="workflow":
        cloud_workflow(a.config)
    elif a.action=="verify":
        m=verify(a.archive); print("Verified",len(m["entries"]),"entries;",m.get("mode"))
    elif a.action=="restore": restore(a.archive,a.destination)
    elif a.action in ("vault-encrypt","vault-decrypt"): vault(a.source,a.destination,a.action=="vault-decrypt")
    else: accounts()

if __name__=="__main__":
    try: main()
    except (OSError,ValueError,RuntimeError,zipfile.BadZipFile,subprocess.SubprocessError) as e:
        print("Android Savior:",e,file=sys.stderr); sys.exit(1)
