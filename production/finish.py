"""Assemble both picture reels at frame boundaries and encode the master PCM once."""
from pathlib import Path
import subprocess as sp,json,hashlib,csv,sys
from captions import captions,words,stamp,D
def probe(f):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_format','-show_streams','-show_chapters','-of','json',str(f)],encoding='utf8'))
def save(p,obj):
    Path(p).write_text(json.dumps(obj,ensure_ascii=False,indent=2),'utf8')
audio=D/'The Handholds.wav'
duration=float(probe(audio)['format']['duration'])
video=D/'The Handholds.mp4'
def subtitles_off():
    """FFmpeg's MOV muxer may force the first tx3g track enabled even with
    -disposition:s:0 0. Clear just track_enabled on that track's tkhd.
    No sample or byte offset changes. Identify the track via ffprobe first."""
    info=probe(video)
    sub,=[s for s in info['streams'] if s['codec_name']=='mov_text']
    if not sub['disposition']['default']:return
    target=int(sub['id'],16)
    def boxes(f,at,stop):
        while at+8<=stop:
            f.seek(at)
            length=int.from_bytes(f.read(4),'big')
            kind=f.read(4)
            if length==1:length=int.from_bytes(f.read(8),'big')
            if length==0:length=stop-at
            assert length>=8 and at+length<=stop
            yield kind,f.tell(),at+length
            at+=length
    with video.open('r+b') as f:
        found=[]
        for k,s,e in boxes(f,0,video.stat().st_size):
            if k!=b'moov':continue
            for typ,a,b in boxes(f,s,e):
                if typ!=b'trak':continue
                for typ2,u,v in boxes(f,a,b):
                    if typ2!=b'tkhd':continue
                    f.seek(u)
                    version=f.read(1)[0]
                    assert version in (0,1)
                    flags=int.from_bytes(f.read(3),'big')
                    f.seek(u+(12 if version==0 else 20))
                    if int.from_bytes(f.read(4),'big')==target:found.append((u+1,flags))
        (off,flags),=found
        f.seek(off)
        f.write((flags & ~1).to_bytes(3,'big'))
    verified=probe(video)
    assert [s['disposition']['default'] for s in verified['streams'][:3]]==[1,1,0]
    save('work/streams.json',verified)
chapters=[(0,'The Handholds'),(3.45,'June | Chalked'),(44.03,'July | Bellman shadow pricing'),(88.74,'A concert of models'),(119.07,'August | AlphaClaw'),(136.17,'The encounter'),(175.54,'Chad and the grace'),(215.84,'September | StickerBook'),(269.95,'The playground'),(276.2,'What we built together'),(294.56,'2027 | The invitation'),(340.22,'Come build with us'),(346.97,'Credits')]
def assemble():
    count=0
    for i in (1,2):
        stream=probe(f'work/reel{i}.mp4')['streams'][0]
        count+=int(stream['nb_frames'])
        assert stream['r_frame_rate']=='30/1'
        if i==1:assert count==5250
    assert count==round(duration*30),(count,duration)
    Path('work/concat.txt').write_text("file 'reel1.mp4'\nduration 175.000\nfile 'reel2.mp4'\n")
    data=';FFMETADATA1\ntitle=The Handholds\nartist=Paul Carver Tiffany III\nalbum=What We Built Together in 2026\ndate=2026-12-18\ncomment=BGI Commons, Omega Builders. Narration performed using Paul Tiffany’s authorized synthetic voice. Written with ChatGPT. Music composed with Suno. See accompanying credits.\n'
    for (t,name),(end,_) in zip(chapters,chapters[1:]+[(duration,'')]):
        data+=f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={round(t*1000)}\nEND={round(end*1000)}\ntitle={name}\n'
    Path('work/chapters.txt').write_text(data,'utf8')
    sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','work/concat.txt','-i',str(audio),'-i',str(D/'English captions.srt'),'-i','work/chapters.txt','-map','0:v:0','-map','1:a:0','-map','2:s:0','-map_metadata','3','-map_chapters','3','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-metadata:s:s:0','handler_name=English','-disposition:s:0','0','-c:v','copy','-c:a','aac','-b:a','320k','-ar','48000','-c:s','mov_text','-movflags','+faststart',str(video)],check=True)
    info=probe(video)
    save('work/streams.json',info)
    assert int(info['streams'][0]['nb_frames'])==count
    assert len(info['chapters'])==len(chapters)
    print('Duration',info['format']['duration'],'streams',[(s['codec_name'],s.get('duration')) for s in info['streams']])
    for k in (0,1):assert abs(float(info['streams'][k]['duration'])-duration)<.04
    # No plaintext duplicate auto-loaded by most players. The companion remains importable.
def audit():
    import numpy as np,soundfile as sf
    from scipy.signal import correlate,correlation_lags
    info=probe(video)
    v,a,sub=info['streams'][:3]
    assert (v['width'],v['height'],v['pix_fmt'],a['channels'],a['sample_rate'],sub['codec_name'])==(1920,1080,'yuv420p',2,'48000','mov_text')
    r=sp.run(['ffmpeg','-nostats','-hide_banner','-i',str(video),'-vn','-af','loudnorm=print_format=json','-f','null','-'],stderr=sp.PIPE,check=True)
    meter=json.JSONDecoder().raw_decode(r.stderr.decode(errors='ignore').split('[Parsed_loudnorm')[-1].split(']',1)[1].strip())[0]
    meter={k:v for k,v in meter.items() if k.startswith('input_')}
    print('MP4',meter)
    master,_=sf.read(audio,dtype='float32')
    decoded=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(video),'-vn','-f','f32le','-']),'<f4').reshape(-1,2)
    assert abs(len(decoded)-len(master))<=1024
    lags=[]
    for t in range(0,350,10):
        ref=master[t*48000:(t+2)*48000,0]
        cut=decoded[t*48000:(t+2)*48000,0]
        lag=correlate(ref,cut).argmax()-len(cut)+1
        lags.append(int(lag))
    corr=float(np.corrcoef(decoded[::40].T)[0,1])
    mono=float(10*np.log10(np.mean(decoded.mean(1)**2)/np.mean(decoded**2)))
    assert max(map(abs,lags))<48 and mono>-3 and float(meter['input_tp'])<-.95
    assert not sub['disposition']['default']
    ct=sp.check_output(['ffmpeg','-v','error','-i',str(video),'-map','0:s','-f','srt','-'],encoding='utf8')
    assert all(text in ct for _,_,text in captions)
    narration=[w for w in words if w['src'][0]=='N']
    bounds=[[a['end'],b['start']] for a,b in zip(narration,narration[1:]) if a['src']!=b['src'] or (a['src']=='N05' and a['p']==13 and b['p']==14)]
    gaps=[[0,narration[0]['start']]]+bounds+[[narration[-1]['end'],duration]]
    assert sum(e-s for s,e in gaps)<60
    report=dict(video=video.name,frames=int(v['nb_frames']),fps=v['r_frame_rate'],duration_s=duration,master_vs_aac_offset_samples_10s_intervals=lags,mono_rms_change_db=mono,channel_correlation=corr,measured_encoded=meter,captions=len(captions),chapters=len(info['chapters']),non_narrated_sections_s=gaps,foreground_budget_s=sum(e-s for s,e in gaps),cantata_gross_s=sum(e['out_s']-e['in_s'] for e in json.load(open('work/edl.json')) if e['src']=='C01'))
    print(report)
    save('work/qc.json',report)
    Path('delivery/SHA256SUMS.txt').write_text(''.join(f'{hashlib.file_digest(f.open("rb"),"sha256").hexdigest()}  {f.name}\n' for f in sorted(D.glob('*')) if f.is_file() and f.name!='SHA256SUMS.txt'),'utf8')
if __name__=='__main__':
    if '--audit' not in sys.argv:assemble()
    if '--audit' not in sys.argv or '--set-captions' in sys.argv:subtitles_off()
    audit()

