"""Run from Handholds. The default rebuild uses cached alignment and archived inputs."""
from pathlib import Path
import sys,subprocess,os,argparse
root=Path(__file__).resolve().parents[1]
os.chdir(root)
os.environ['PYTHONPATH']=str(root/'work/vendor')
os.environ['PYTHONUTF8']='1'
def run(*args):
    subprocess.run([sys.executable,*args],check=True)
parser=argparse.ArgumentParser()
parser.add_argument('--cpu',action='store_true',help='Use x264 instead of NVIDIA NVENC.')
parser.add_argument('--preview',action='store_true',help='Rebuild audio, captions and low-resolution preview only.')
parser.add_argument('--finish',action='store_true',help='Reuse the two finished silent reels.')
parser.add_argument('--serial',action='store_true',help='Process one reel at a time.')
args=parser.parse_args()
run('production/freeze.py')
if not args.finish:
    run('production/ingest.py')
    run('production/mix.py')
    run('production/package.py')
    if args.preview:
        run('production/render.py')
        run('production/review.py','work/preview.mp4')
        sys.exit(0)
    jobs=[]
    for i,region in [(1,['--end','175']),(2,['--start','175'])]:
        cmd=['-u','production/render.py','--final','--video-only',*region,'--out',f'work/reel{i}.mp4']
        if args.cpu:cmd.append('--cpu')
        if args.serial:run(*cmd)
        else:jobs.append(subprocess.Popen([sys.executable,*cmd]))
    if any([job.wait() for job in jobs]):raise RuntimeError('A reel did not complete.')
else:run('production/package.py')
run('production/finish.py')
run('production/review.py','delivery/The Handholds.mp4')

