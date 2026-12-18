"""Run from Handholds. Preserve original file names and tag-based identity."""
from pathlib import Path
import csv,subprocess,json,hashlib
from collections import defaultdict
import numpy as np
def run(args):
    return subprocess.check_output(args)
def read_audio(f,sr=48000,ch=2,fx='anull'):
    return np.frombuffer(run(['ffmpeg','-v','error','-i',str(f),'-vn','-af',fx,'-ac',str(ch),'-ar',str(sr),'-f','f32le','-']),'<f4').reshape(-1,ch)
def sources():
    return {r['asset']:r['source'] for r in json.loads(Path('work/inputs.json').read_text('utf8'))}
if __name__=='__main__':
    by_id=defaultdict(list)
    for f in Path('audio').glob('*.mp3'):
        probe=json.loads(run(['ffprobe','-v','error','-show_format','-of','json',str(f)]))['format']
        by_id[probe['tags']['comment'].split('id=')[-1]].append((f,probe))
    rows=list(csv.DictReader(open('manifest.csv',encoding='utf-8-sig')))
    for r in rows:
        opts=by_id[r['suno_id']]
        assert opts and len({hashlib.sha256(f.read_bytes()).hexdigest() for f,p in opts})==1
        f,p=opts[0]
        assert abs(float(p['duration'])-float(r['duration_s']))<.03
        r.update(source=str(f),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),metadata=p['tags'],measured_s=p['duration'])
        print(r['asset'],r['take'],p['duration'],f)
    Path('work/inputs.json').write_text(json.dumps(rows,indent=2,ensure_ascii=False),'utf8')

