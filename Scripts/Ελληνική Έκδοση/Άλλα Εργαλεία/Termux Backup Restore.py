import tempfile, stat
EL = True
import os, sys, time, zipfile, shutil, subprocess, re, hashlib, json
from pathlib import Path
from datetime import datetime
TERMUX_ROOT = Path('/data/data/com.termux/files')
HOME_ROOT = Path('/data/data/com.termux/files/home')
DOWNLOADS_ZIP = Path('/storage/emulated/0/Download/name_backup.zip')
DOWNLOADS_DIR = DOWNLOADS_ZIP.parent
CONFIG_FILE = 'backup_config.json'
EXCLUDE_DIR_NAMES = {'cache', '.cache', 'tmp', '.tmp'}
DEFAULT_EXCLUDE_REL_PREFIXES = [Path('home/storage'), Path('usr/var/cache/apt/archives'), Path('usr/var/log'), Path('usr/tmp')]

def have(cmd: str) -> bool:
    return shutil.which(cmd) is not None

def run(cmd, capture=False):
    try:
        if capture:
            p = subprocess.run(cmd, capture_output=True, text=True)
            return (p.returncode, p.stdout or '', p.stderr or '')
        else:
            return (subprocess.run(cmd, check=False).returncode, '', '')
    except Exception as e:
        return (1, '', str(e))

def termux_storage_ready() -> bool:
    return Path('/storage/emulated/0').exists()

def should_exclude(rel_path: Path, exclude_prefixes) -> bool:
    for p in exclude_prefixes:
        try:
            rel_path.relative_to(p)
            return True
        except Exception:
            pass
    if set(rel_path.parts) & EXCLUDE_DIR_NAMES:
        return True
    return False

def human_bytes(n: int) -> str:
    units = ['B', 'KB', 'MB', 'GB', 'TB']
    f = float(n)
    for u in units:
        if f < 1024.0:
            return f'{f:.2f} {u}'
        f /= 1024.0
    return f'{f:.2f} PB'

def load_config():
    default = {'mode': 'full', 'include_caches': False, 'compression_level': 6, 'split_part_mb': 50, 'enable_home_manifest': True}
    if not Path(CONFIG_FILE).exists():
        Path(CONFIG_FILE).write_text(json.dumps(default, indent=2), encoding='utf-8')
        return default
    try:
        cfg = json.loads(Path(CONFIG_FILE).read_text(encoding='utf-8'))
        for k, v in default.items():
            cfg.setdefault(k, v)
        return cfg
    except Exception:
        return default

def preflight():
    if not TERMUX_ROOT.exists():
        print('[!] Termux root not found. Run inside Termux.')
        return False
    if not termux_storage_ready():
        print('[!] Storage not ready. Run: termux-setup-storage')
        return False
    DOWNLOADS_DIR.mkdir(parents=True, exist_ok=True)
    return True

def estimate_size(source_root: Path, exclude_prefixes) -> int:
    total = 0
    for root, dirs, files in os.walk(source_root, topdown=True, followlinks=False):
        root_p = Path(root)
        rel_root = root_p.relative_to(source_root)
        if rel_root != Path('.') and should_exclude(rel_root, exclude_prefixes):
            dirs[:] = []
            continue
        keep_dirs = []
        for d in dirs:
            rel_d = (root_p / d).relative_to(source_root)
            if should_exclude(rel_d, exclude_prefixes):
                continue
            keep_dirs.append(d)
        dirs[:] = keep_dirs
        for f in files:
            fp = root_p / f
            try:
                if fp.is_symlink():
                    continue
            except Exception:
                continue
            rel_f = fp.relative_to(source_root)
            if should_exclude(rel_f, exclude_prefixes):
                continue
            try:
                total += fp.stat().st_size
            except Exception:
                pass
    return total

def collect_metadata(tmp_dir: Path, enable_home_manifest: bool):
    meta = tmp_dir / 'meta'
    meta.mkdir(parents=True, exist_ok=True)
    if have('pkg'):
        rc, out, err = run(['pkg', 'list-installed'], capture=True)
        (meta / 'pkg_list_installed.txt').write_text(out if out else err, encoding='utf-8')
    else:
        (meta / 'pkg_list_installed.txt').write_text('pkg not found\n', encoding='utf-8')
    try:
        rc, out, err = run([sys.executable, '-m', 'pip', 'freeze'], capture=True)
        (meta / 'pip_freeze.txt').write_text(out if out else err, encoding='utf-8')
    except Exception as e:
        (meta / 'pip_freeze.txt').write_text(str(e), encoding='utf-8')
    if have('termux-info'):
        rc, out, err = run(['termux-info'], capture=True)
        (meta / 'termux_info.txt').write_text(out if out else err, encoding='utf-8')
    else:
        (meta / 'termux_info.txt').write_text('termux-info not available\nInstall: pkg install termux-tools\n', encoding='utf-8')
    (meta / 'backup_created.txt').write_text(datetime.now().isoformat(), encoding='utf-8')

def message(en, el):
    return el if EL else en


def stream_digest(stream, output=None):
    digest=hashlib.sha256()
    for block in iter(lambda:stream.read(256*1024),b''):
        if output is not None:
            output.write(block)
        digest.update(block)
    return digest.hexdigest()


def make_backup(mode: str, include_caches: bool, compression_level: int, enable_home_manifest: bool):
    if not preflight():
        return
    root=TERMUX_ROOT if mode=='full' else HOME_ROOT
    if not root.is_dir():
        raise FileNotFoundError(root)
    def exclude(path):
        return not include_caches and should_exclude(path.relative_to(TERMUX_ROOT),DEFAULT_EXCLUDE_REL_PREFIXES)
    def fail(error):
        raise error
    print(message("Creating unencrypted local backup","Δημιουργία τοπικού αντιγράφου χωρίς κρυπτογράφηση"),DOWNLOADS_ZIP)
    total=skipped=0
    with tempfile.TemporaryDirectory(dir=DOWNLOADS_DIR,prefix='.dedsec-') as tmp:
        tmp=Path(tmp)
        collect_metadata(tmp,False)
        partial=tmp/'backup.partial'
        with zipfile.ZipFile(partial,'x',zipfile.ZIP_DEFLATED,compresslevel=int(compression_level)) as zf:
            for p in (tmp/'meta').iterdir():
                zf.write(p,p.relative_to(tmp).as_posix())
            zf.writestr('meta/format.json',json.dumps({'format':'dedsec-termux','version':6,'mode':mode}))
            manifest=tmp/'manifest'
            with manifest.open('w',encoding='utf-8') as hashes:
                for base,dirs,files in os.walk(root,onerror=fail,followlinks=False):
                    base=Path(base)
                    dirs[:]=[d for d in dirs if not (base/d).is_symlink() and not exclude(base/d)]
                    for name in files:
                        path=base/name
                        if path.is_symlink() or not path.is_file() or exclude(path):
                            skipped+=1
                            continue
                        arc=path.relative_to(TERMUX_ROOT).as_posix()
                        info=zipfile.ZipInfo.from_file(path,arc,strict_timestamps=False)
                        info.compress_type=zipfile.ZIP_DEFLATED
                        info._compresslevel=int(compression_level)
                        with path.open('rb') as src,zf.open(info,'w',force_zip64=True) as dst:
                            digest=stream_digest(src,dst)
                        if enable_home_manifest and arc.startswith('home/') and not any(c in arc for c in '\r\n'):
                            hashes.write(digest+'  '+arc[5:]+'\n')
                        total+=1
                        if total%1500==0:
                            print(total, message("files","αρχεία"))
            if enable_home_manifest:
                zf.write(manifest,'meta/home_manifest_sha256.txt')
        with zipfile.ZipFile(partial) as check:
            if check.testzip() is not None:
                raise ValueError(message("ZIP verification failed","Αποτυχία επαλήθευσης ZIP"))
        os.replace(partial,DOWNLOADS_ZIP)
    print(message("Verified files","Επαληθευμένα αρχεία"),total,message("Skipped","Παραλείφθηκαν"),skipped,human_bytes(DOWNLOADS_ZIP.stat().st_size))


def safe_target(root,name):
    if not name or Path(name).is_absolute() or any(p in ('','.','..') for p in name.split('/')):
        raise ValueError('Unsafe backup path')
    path=root
    for part in name.split('/'):
        path=path/part
        if path.is_symlink():
            raise ValueError('Symlink in restore path')
    return path


def safe_extract(zf,member,target_dir):
    path=safe_target(target_dir,member.filename)
    if path.name=='.private-notes-v1' and path.exists():
        with path.open('rb') as local,zf.open(member) as remote:
            if stream_digest(local)!=stream_digest(remote):
                raise ValueError(message("Private notebook conflict","Σύγκρουση ιδιωτικών σημειώσεων"))
        return
    path.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd,'wb') as out,zf.open(member) as src:
            shutil.copyfileobj(src,out,256*1024)
        perms=(member.external_attr>>16)&0o700
        os.chmod(tmp,perms|0o600)
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def restore_zip(mode: str):
    if not preflight() or not DOWNLOADS_ZIP.is_file():
        print(message("Backup not found","Δεν βρέθηκε αντίγραφο"))
        return
    with zipfile.ZipFile(DOWNLOADS_ZIP) as zf:
        entries=zf.infolist()
        if mode=='dry':
            for m in entries[:250]:
                print(repr(m.filename),human_bytes(m.file_size))
            return
        if not any(n.startswith('meta/') for n in zf.namelist()):
            raise ValueError(message("Expected Termux backup","Απαιτείται αντίγραφο Termux"))
        if len(set(zf.namelist()))!=len(entries):
            raise ValueError("Duplicate ZIP entries")
        payload=[m for m in entries if not m.filename.startswith('meta/') and not m.is_dir()]
        # Earlier HOME-only ZIPs stored paths relative to HOME.
        legacy='meta/format.json' not in zf.namelist()
        flat=legacy and not any(m.filename.startswith(('home/','usr/')) for m in payload)
        target=HOME_ROOT if flat else TERMUX_ROOT
        if not flat and mode=='home':
            payload=[m for m in payload if m.filename.startswith('home/')]
        if not payload:
            raise ValueError(message("No matching files","Δεν υπάρχουν αντίστοιχα αρχεία"))
        total=0
        for m in payload:
            safe_target(target,m.filename)
            if stat.S_ISLNK(m.external_attr>>16):
                raise ValueError('Unexpected symlink')
            total+=m.file_size
        print(message("Matching files will be overwritten in","Θα αντικατασταθούν τα αντίστοιχα αρχεία στο"),target,len(payload),human_bytes(total))
        if input(message("Type RESTORE to continue: ","Πληκτρολογήστε RESTORE για συνέχεια: ")).strip()!='RESTORE':
            return
        if zf.testzip() is not None:
            raise ValueError('CRC failure')
        for m in payload:
            safe_extract(zf,m,target)
        print(message("Restored files","Αρχεία που επαναφέρθηκαν"),len(payload))


def parse_pkg_names(pkg_list_text: str):
    names = []
    for line in pkg_list_text.splitlines():
        line = line.rstrip("\r\n")
        if not line or line.lower().startswith('listing'):
            continue
        token = line.split()[0]
        if '/' in token:
            token = token.split('/')[0]
        if re.match('^[a-z0-9][a-z0-9+.-]*$', token):
            names.append(token)
    return sorted(set(names))

def restore_assistant():
    if not preflight():
        return
    if not DOWNLOADS_ZIP.exists():
        print('[!] Backup not βρέθηκε.')
        return
    if not have('pkg'):
        print('[!] pkg not found.')
        return
    with zipfile.ZipFile(DOWNLOADS_ZIP, 'r') as zf:

        def read_member(name):
            try:
                with zf.open(name, 'r') as f:
                    return f.read().decode('utf-8', errors='ignore')
            except Exception:
                return ''
        pkg_text = read_member('meta/pkg_list_installed.txt')
        pip_text = read_member('meta/pip_freeze.txt')
    pkgs = parse_pkg_names(pkg_text)
    pip_lines = [ln.strip() for ln in pip_text.splitlines() if ln.strip() and (not ln.startswith('#'))]
    print(f'Packages: {len(pkgs)} | Pip lines: {len(pip_lines)}')
    if pkgs and input('Reinstall Termux packages? (y/N): ').strip().lower() == 'y':
        run(['pkg', 'update', '-y'])
        for i in range(0, len(pkgs), 45):
            part = pkgs[i:i + 45]
            run(['pkg', 'install', '-y', *part])
    if pip_lines and input('Reinstall pip packages? (y/N): ').strip().lower() == 'y':
        run([sys.executable, '-m', 'pip', 'install', '--upgrade', 'pip', 'setuptools', 'wheel'])
        req = Path('.dedsec_requirements.txt')
        req.write_text('\n'.join(pip_lines) + '\n', encoding='utf-8')
        run([sys.executable, '-m', 'pip', 'install', '-r', str(req)])
        try:
            req.unlink()
        except Exception:
            pass

def split_file(path: Path,part_mb: int=50):
    if not path.is_file() or part_mb<1:
        raise ValueError(message("Missing ZIP or invalid part size","Λείπει το ZIP ή το μέγεθος είναι άκυρο"))
    size=part_mb*1024**2
    count=(path.stat().st_size+size-1)//size
    digest=hashlib.sha256()
    with path.open('rb') as src:
        for i in range(1,count+1):
            target=path.with_name(path.name+f'.part{i:02d}')
            remaining=size
            with target.open('wb') as out:
                while remaining:
                    block=src.read(min(remaining,256*1024))
                    if not block:
                        break
                    out.write(block)
                    digest.update(block)
                    remaining-=len(block)
            print(target.name)
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        index=Path(tmp)/'index.json'
        index.write_text(json.dumps({'count':count,'sha256':digest.hexdigest()}),encoding='utf-8')
        os.replace(index,path.with_name(path.name+'.parts.json'))
    print(message("Parts written","Τμήματα"),count)


def join_parts(base_zip: Path):
    parts=[]
    for p in base_zip.parent.glob(base_zip.name+'.part*'):
        tail=p.name[len(base_zip.name)+5:]
        if tail.isdecimal() and p.is_file():
            parts.append((int(tail),p))
    parts.sort()
    index=base_zip.with_name(base_zip.name+'.parts.json')
    expected=None
    if index.exists():
        manifest=json.loads(index.read_text(encoding='utf-8'))
        count=manifest['count']
        if type(count) is not int or count<1 or count>len(parts):
            raise ValueError('Missing ZIP parts')
        parts=parts[:count]
        expected=manifest['sha256']
        if not isinstance(expected,str) or not re.fullmatch('[0-9a-f]{64}',expected):
            raise ValueError('Invalid split checksum')
    if not parts or any(i!=n for n,(i,_) in enumerate(parts,1)):
        raise ValueError(message("Missing or duplicate ZIP part","Ελλιπές ή διπλό τμήμα ZIP"))
    with tempfile.TemporaryDirectory(dir=base_zip.parent) as tmp:
        target=Path(tmp)/'joined.zip'
        with target.open('wb') as out:
            for _,p in parts:
                with p.open('rb') as src:
                    shutil.copyfileobj(src,out,256*1024)
        if expected is not None:
            with target.open('rb') as src:
                if stream_digest(src)!=expected:
                    raise ValueError('Split checksum mismatch')
        with zipfile.ZipFile(target) as zf:
            if zf.testzip() is not None:
                raise ValueError('CRC failure')
        os.replace(target,base_zip)
    print(message("Verified ZIP","Επαληθευμένο ZIP"),base_zip)


def verify_home_manifest():
    if not DOWNLOADS_ZIP.exists():
        print('[!] Backup not βρέθηκε.')
        return
    with zipfile.ZipFile(DOWNLOADS_ZIP, 'r') as zf:
        try:
            with zf.open('meta/home_manifest_sha256.txt', 'r') as f:
                manifest = f.read().decode('utf-8', errors='ignore').splitlines()
        except Exception:
            print('[!] No home manifest in Backup. Enable it in config and re-Backup.')
            return
    print('[*] Verifying HOME files against manifest...')
    ok = bad = missing = 0
    for line in manifest:
        line = line.rstrip("\r\n")
        if not line:
            continue
        try:
            h, rel = line.split('  ', 1)
        except Exception:
            continue
        fp = safe_target(HOME_ROOT,rel)
        if not fp.exists():
            missing += 1
            continue
        try:
            with fp.open('rb') as src:
                hh=stream_digest(src)
            if hh == h:
                ok += 1
            else:
                bad += 1
        except Exception:
            bad += 1
    print(f'OK: {ok} | Changed: {bad} | Λείπει: {missing}')

def menu():
    cfg = load_config()
    while True:
        print('\n=== DedSec Backup/Restore v6 (No-Root) ===')
        print(f"Config: {CONFIG_FILE}  (mode={cfg['mode']}, caches={cfg['include_caches']}, comp={cfg['compression_level']})")
        print('1) Αντίγραφο με τις τρέχουσες ρυθμίσεις')
        print('2) Επαναφορά FULL')
        print('3) Επαναφορά HOME-only')
        print('4) Dry LIST')
        print('5) Restore Assistant (reinstall pkgs/pip)')
        print('6) Split name_backup.zip')
        print('7) Join parts into name_backup.zip')
        print('8) Verify HOME manifest (if present)')
        print('9) Έξοδος')
        c = input('> ').strip()
        if c == '1':
            make_backup(cfg['mode'], bool(cfg['include_caches']), int(cfg['compression_level']), bool(cfg['enable_home_manifest']))
        elif c == '2':
            restore_zip('full')
        elif c == '3':
            restore_zip('home')
        elif c == '4':
            restore_zip('dry')
        elif c == '5':
            restore_assistant()
        elif c == '6':
            split_file(DOWNLOADS_ZIP, int(cfg.get('split_part_mb', 50)))
        elif c == '7':
            join_parts(DOWNLOADS_ZIP)
        elif c == '8':
            verify_home_manifest()
        elif c == '9':
            break
        else:
            print('[!] Μη έγκυρη επιλογή.')
if __name__ == '__main__':
    try:
        menu()
    except KeyboardInterrupt:
        print('\n[!] Ακυρώθηκε.')
