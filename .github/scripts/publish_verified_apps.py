"""Publish the checksum-pinned Android test bundle and preserve the current Linux builds."""
from pathlib import Path
import hashlib,json,os,re,subprocess,tempfile,shutil

def call(*args):
    return subprocess.check_output(args,text=True).strip()

def run(*args):
    subprocess.run(args,check=True)

def require(condition,message):
    if not condition: raise ValueError(message)

def sha(path):
    with path.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()

def validate_config(cfg):
    tag=cfg['tag']
    rows=cfg['assets']
    scripts=cfg['scripts']
    require(re.fullmatch(r'apps-v[0-9]+\.[0-9]+\.[0-9]+-test-[0-9]+',tag),'Unexpected tag')
    require(cfg['sourceTag']=='dedsec-launcher-'+tag[5:],'Unexpected source build')
    require(len(rows)==29 and sum(a['platform']=='Android' for a in rows)==14 and sum(a['platform']=='Linux' for a in rows)==15,'Incomplete catalogue')
    require({a['filename']:a['path'] for a in scripts}=={'Android-Savior.py':'Scripts/Developer Base/Android Savior.py','Android-Savior-el.py':'Scripts/Ελληνική Έκδοση/Βάση Προγραμματιστή/Android Savior.py'},'Unexpected scripts')
    require(len({a['filename'] for a in rows+scripts})==len(rows)+len(scripts),'Duplicate name')
    for a in rows+scripts:
        require(re.fullmatch('[a-zA-Z0-9][a-zA-Z0-9._-]+',a['filename']) and re.fullmatch('[a-f0-9]{64}',a['sha256']) and 0<a['bytes']<2**31,'Invalid file metadata')
    for i,a in enumerate(rows):
        prefix='https://github.com/dedsec1121fk/'
        release='Android-Apps/releases/download/'+cfg['sourceTag'] if i<5 else 'DedSec-Project/releases/download/apps-v3.3.69-test-46317401079-46313097605'
        require(a['url']==prefix+release+'/'+a['filename'],'Unexpected source URL')
        require((a['platform']=='Android')==a['filename'].endswith('.apk'),'Wrong package type')

def publish():
    repo=os.environ['GITHUB_REPOSITORY']
    require(repo=='dedsec1121fk/DedSec-Project' and os.environ['GITHUB_REF']=='refs/heads/main','Wrong destination')
    cfg=json.loads(Path('.github/verified-apps-release.json').read_text())
    # Retain the immutable historical request while following the repository rename.
    for asset in cfg['assets']:
        asset['url'] = asset['url'].replace('https://github.com/dedsec1121fk/DedSec/releases/download/', 'https://github.com/dedsec1121fk/DedSec-Project/releases/download/', 1)
    validate_config(cfg)
    tag=cfg['tag']
    rows=cfg['assets']; scripts=cfg['scripts']
    def api(path):return json.loads(call('gh','api','repos/'+repo+'/'+path))
    title='DedSec Apps '+cfg['launcherVersion']+' · ARM64'
    def release():
        candidates=[r for r in api('releases?per_page=100') if r['tag_name']==tag or
                    (r['draft'] and r['name']==title and r['target_commitish']==cfg.get('draftCommit'))]
        require(len(candidates)<=1,'Ambiguous release')
        return candidates[0] if candidates else None
    def change(method,path,**data):
        response=subprocess.check_output(['gh','api','--method',method,'repos/'+repo+'/'+path,'--input','-'],
            input=json.dumps(data).encode('utf-8'))
        return json.loads(response)
    def upload(rid,path):
        import http.client
        connection=http.client.HTTPSConnection('uploads.github.com',timeout=480)
        try:
            headers={'User-Agent':'DedSec-Release','Content-Type':'application/octet-stream',
                     'Content-Length':str(path.stat().st_size),'Authorization':'Bearer '+os.environ['GH_TOKEN']}
            with path.open('rb') as body:
                connection.request('POST',f'/repos/{repo}/releases/{rid}/assets?name={path.name}',body,headers)
                response=connection.getresponse()
                require(response.status==201,f'Upload failed {path.name} HTTP {response.status}')
                return json.loads(response.read())
        finally:
            connection.close()
    def assets(rid):return {a['name']:a for a in api(f'releases/{rid}/assets?per_page=100')}
    def valid(item,row):
        return item and item['state']=='uploaded' and item['size']==row['bytes'] and item.get('digest')=='sha256:'+row['sha256']
    tools=Path(os.environ['ANDROID_HOME'])/'build-tools'
    signer=sorted(tools.glob('*/apksigner'))[-1]
    with tempfile.TemporaryDirectory() as work:
        paths={}
        for i,a in enumerate(rows+scripts):
            path=Path(work)/a['filename']
            if i>=len(rows):shutil.copyfile(a['path'],path)
            else:run('curl','-fsSL','--retry','3','--max-time','600','--proto','=https','--proto-redir','=https','-o',str(path),a['url'])
            require(path.stat().st_size==a['bytes'] and sha(path)==a['sha256'],'Source checksum mismatch '+path.name)
            if path.suffix=='.apk':
                cert=call(signer,'verify','--print-certs',path)
                if i<5:
                    require('8468565a2fbeabcf83725e3db0a71784c2fd0171dcf7705daef8a8a39177980d' in cert,'TEST certificate mismatch')
                    meta=call(signer.with_name('aapt'),'dump','badging',path).splitlines()[0]
                    require("versionName='"+a['version']+"'" in meta,'Version mismatch')
                    print('Verified:',meta,flush=True)
            paths[path.name]=path
        checksum=Path(work)/'SHA256SUMS.txt'
        checksum.write_text(''.join(a['sha256']+'  '+a['filename']+'\n' for a in rows+scripts))
        paths[checksum.name]=checksum
        expected=rows+scripts+[dict(filename=checksum.name,bytes=checksum.stat().st_size,sha256=sha(checksum))]
        rel=release()
        if not rel:
            rel=change('POST','releases',tag_name=tag,target_commitish=os.environ['GITHUB_SHA'],
                       name=title,draft=True,prerelease=True,make_latest='false',
                       body='Signed preview. Android launcher and standalone packages, both Android Savior scripts and the unchanged Linux packages. Verify SHA256SUMS.txt before installing. Android emulator testing does not cover every phone. / Εφαρμογές Android, δύο εκδόσεις του script Android Savior και τα υπάρχοντα πακέτα Linux. Ελέγξτε το SHA256SUMS.txt πριν από την εγκατάσταση.')
        rid=rel['id']
        print('Release',rid,rel['tag_name'],rel['draft'],rel['prerelease'],rel['target_commitish'],flush=True)
        require(rel['name']==title,'Unexpected release title')
        if rel['draft']:
            require(rel['target_commitish'] in {cfg.get('draftCommit'),os.environ['GITHUB_SHA']} or
                    (rel['tag_name']==tag and rel['author']['login']=='github-actions[bot]'),'Unexpected draft target')
        else:
            require(rel['tag_name']==tag and rel['prerelease'],'Unexpected public release')
        before=assets(rid)
        for row in expected:
            name=row['filename']
            if name in before:require(valid(before[name],row),'Different asset already present '+name)
            else:
                require(rel['draft'],'Cannot modify published release')
                require(valid(upload(rid,paths[name]),row),'Upload mismatch '+name)
                print('Confirmed upload',name,flush=True)
        after=assets(rid)
        require(set(after)==set(paths) and all(valid(after.get(a['filename']),a) for a in expected),'Incomplete or unexpected upload')
        if rel['draft']:
            change('PATCH',f'releases/{rid}',tag_name=tag,draft=False,prerelease=True,make_latest='false')
        final=api(f'releases/{rid}')
        require(not final['draft'] and final['prerelease'] and final['tag_name']==tag,'Unexpected published state')
        for a in expected:
            name=a['filename']
            target=f'https://github.com/{repo}/releases/download/{tag}/{name}'
            dest=Path(work)/'readback'
            run('curl','-fsSL','--retry','4','--retry-all-errors','--max-time','600','--proto','=https','--proto-redir','=https','-o',dest,target)
            require(dest.stat().st_size==a['bytes'] and sha(dest)==a['sha256'],'Readback mismatch '+name)
            print('Public download verified:',name,flush=True)
            dest.unlink()
        print('Published',tag,rid,flush=True)

if __name__=='__main__':publish()
