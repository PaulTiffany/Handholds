"""Snapshot exactly the used project dependencies plus key evidence and notices."""
from pathlib import Path
import shutil,json,hashlib,subprocess,sys
lock=Path('sources/checksums.json')
def sha(f):
    with f.open('rb') as a:return hashlib.file_digest(a,'sha256').hexdigest()
def intake():
    files=set(json.load(open('work/preview-files.json',encoding='utf8')))
    for f in Path('work').glob('reel*-files.json'):files.update(json.load(f.open()))
    files.update(r['source'] for r in json.load(open('work/inputs.json')))
    files.update(['../chalked/surface/'+s for s in ['LICENSE','EULA.md','SPRINT_BRIEF.md','index.html','README.md']])
    files.update(['../compitum-fabricpc/experiments/fabricpc/'+s for s in ['FINAL_SYNTHESIS.md','tranche6_5/REPORT.md','tranche7/REPORT.md']])
    files.update(['../AlphaClaw/'+s for s in ['RESEARCH.md','assets/chad/PROVENANCE.md','contributor/README.md','PHILOSOPHY.md']])
    files.update(['../come-to-AGI-26/LICENSE','../come-to-AGI-26/BGI-Open-Build/index.html'])
    files.update('../stickerbook/'+s for s in ['LICENSE','NOTICE','README.md','docs/RESPONSIBLE_USE.md','video/data/proof.json','web/README.md'])
    files.update(['sources/wiki/Home.md','sources/wiki/Contributing.md','sources/alpha/LICENSE','sources/alpha/LICENSE-MEDIA','sources/alpha/VIDEO.md','sources/alpha/assets/diagrams/measurement-path.svg'])
    files.update(['sources/'+n for n in ['board-test.json','gestures.json','measurement-path.png','commons.html','team.html','constitution.pdf','sprint.html']])
    files.update(str(f) for f in Path('timing').glob('*.tsv'))
    files.update(['manifest.csv','ASTRA_HANDOFF.md','SCRIPT.md'])
    files.update(str(f) for f in Path('work').glob('???.npy'))
    files.update(['work/aligned.json','work/post.npy','work/sync.json'])
    files.add('sources/wiki-Aug15.md')
    Path('sources/wiki-Aug15.md').write_bytes(subprocess.check_output(['git','-C','sources/wiki','show','1df625c:Contributor-Workspace.md']))
    data=[]
    for fn in sorted(files):
        f=Path(fn)
        if not f.exists():raise FileNotFoundError(fn)
        dest=f
        if f.parts[0]=='..':
            dest=Path('sources/projects').joinpath(*f.parts[1:])
            dest.parent.mkdir(parents=True,exist_ok=True)
            if not dest.exists():shutil.copyfile(f,dest)
            assert sha(f)==sha(dest),str(f)
        data.append(dict(original=f.as_posix(),path=dest.as_posix(),bytes=dest.stat().st_size,sha256=sha(dest)))
    lock.write_text(json.dumps(data,indent=1,ensure_ascii=False),'utf8')
def verify():
    data=json.loads(lock.read_text('utf8'))
    for row in data:
        assert sha(Path(row['path']))==row['sha256'],row
    print(len(data),'source files verified')
if __name__=='__main__':
    if '--snapshot' in sys.argv:intake()
    verify()

