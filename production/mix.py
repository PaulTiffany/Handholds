"""48 kHz edit. Units are seconds and dB. Run from project root."""
from ingest import *
import soundfile as sf
from scipy.ndimage import gaussian_filter1d, maximum_filter1d,minimum_filter1d
from scipy.signal import fftconvolve
R=48000
def samp(x):return round(x*R)
def db(n):return 10**(n/20)
def meter(a):
    return 10*np.log10(np.mean(a*a)+1e-12)
def fade(a,front,tail):
    a=a.copy()
    for v,l in [(a,front),(a[::-1],tail)]:
        n=samp(l)
        if n:v[:n]*=np.sin(np.linspace(0,np.pi/2,n))[:,None]**2
    return a
def level(a,target,variation,window):
    y=a[:len(a)//480*480].reshape(-1,480,2)
    ms=np.mean(y*y,axis=(1,2))
    ref=np.percentile(ms,75)
    energy=gaussian_filter1d(ms,window*100)
    adjust=np.clip(target-10*np.log10(np.maximum(energy,.24*ref)),target-10*np.log10(ref)-variation,target-10*np.log10(ref)+variation)
    a=a.copy()
    for c in range(2):
        a[:,c]*=np.interp(np.arange(len(a)),np.arange(len(ms))*480+240,db(adjust))
    return a
def tempo(a,speed):
    if speed==1:return a
    args=['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af',f'atempo={speed}','-f','f32le','-']
    return np.frombuffer(subprocess.check_output(args,input=a.astype('f').tobytes()),'<f4').reshape(-1,2)
raw=sources()
W=json.loads(Path('work/aligned.json').read_text())
spoken=[];music=[];cues={};words=[];edl=[];pos=0
def cue(name):
    cues[name]=round(pos,5)
def voice(k,lo,hi,speed,gap,tag):
    global pos
    cue(tag)
    a=read_audio(raw[k],fx='highpass=f=67,equalizer=f=245:t=q:w=1.12:g=-1.3,equalizer=f=3150:t=q:w=0.76:g=1.4')
    a=level(a,-20,4.8,.49)
    ws=[x for x in W[k] if lo<=x['s']<hi]
    # Trim inside long pauses only. Keep breaths at either edge and the entire encounter.
    removals=[]
    for left,right in zip(ws,ws[1:]):
        l,r=left['e'],right['s']
        keep=gap
        if k=='N03' and r>17: continue
        if k=='N04' and left['p'] in [2,6]:keep=.92
        if k=='N05' and left['p']>=16:keep=.88 if left['p']==16 and r>98 else .61
        if r-l>keep+.12:removals.append((l+keep*.54,r-keep*.46))
    if k=='N05' and lo==0:
        # Remove two false starts between repeated words.
        removals=[(l,r) for l,r in removals if not 64<l<66]+[(29.21,29.705),(64.535,65.825)]
        removals.sort()
        ws=[x for x in ws if '…' not in x['t']]
    start=pos; pieces=[];ranges=[]
    for l,r in removals+[(hi,hi)]:
        if l<=lo:continue
        part=fade(a[samp(lo):samp(l)],.012 if len(pieces) else .025,.018 if l!=hi else (.006 if k=='N03' else .055))
        ranges.append([lo,l,sum(map(len,pieces))/R])
        pieces.append(part)
        lo=r
    whole=np.concatenate(pieces)
    v=tempo(whole,speed)
    scale=len(v)/len(whole)
    spoken.append((pos,v))
    def master(t):
        for a0,b0,d in ranges:
            if a0-.015<=t<=b0+.015:return round(start+(d+min(b0,max(a0,t))-a0)*scale,4)
        raise Exception((k,t))
    for x in ws:
        words.append(dict(src=k,at=x['s'],to=x['e'],p=x['p'],text=x['t'],start=master(x['s']),end=master(x['e'])))
    for a0,b0,d in ranges:
        edl.append(dict(src=k,in_s=a0,out_s=b0,start=round(start+d*scale,5),end=round(start+(d+b0-a0)*scale,5),rate=round(1/scale,6)))
    pos+=len(v)/R
    print(tag, round(start,2),round(pos,2),round(pos-start,2))
def musicclip(k,offset,lo,hi,fi,fo,goal,role,rate=1.):
    fx='highpass=f=40'
    if k[0]=='U':fx+=',equalizer=f=1800:t=q:w=0.6:g=-3.9,equalizer=f=260:t=q:w=1.1:g=-1.8'
    m=read_audio(raw[k],fx=fx)[samp(lo):samp(hi)]
    m=tempo(m,rate)
    m=fade(level(m,goal,3,.86),fi,fo)
    music.append((offset,m,k))
    edl.append(dict(src=k,in_s=lo,out_s=hi,start=round(offset,5),end=round(offset+len(m)/R,5),rate=rate,role=role,fade_in=fi,fade_out=fo))
    if k=='C01':
        for x in W[k]:
            if lo<=x['s']<hi:words.append(dict(src=k,at=x['s'],to=x['e'],p=x['p'],text=x['t'],start=round(offset+x['s']-lo,4),end=round(offset+x['e']-lo,4)))
def song(name,lo,hi,fi,fo,extra=0,over=0,goal=-21):
    global pos
    pos-=over
    cue(name)
    musicclip('C01',pos,lo,hi,fi,fo,goal,name)
    pos+=hi-lo+extra
song('prelude',0,3.905,.04,.32,-.28)
voice('N01',0,81.18,1.012,.54,'board')
cue('reading')
pos+=7.82
voice('N02',0,22.28,1.018,.57,'concert')
musicclip('U01',cues['board']-.45,0,109.96,.78,1.5,-23.1,'I',109.96/(pos-cues['board']+.88))
song('voices',2.01,11.99,.25,.52,-.42,.26)
voice('N03',0,50,1,.72,'alpha')
musicclip('U02',cues['alpha']-.19,0,50,.43,.75,-23.5,'IIa')
song('encounter',49.65,56.99,.6,.48,-.28,.14,-22.6)
voice('N04',0,36.05,1.035,.55,'chad')
musicclip('U02',cues['chad']-.16,56.97,56.97+pos-cues['chad']+.42,.14,.87,-23,'IIb')
song('grace',11.75,20.51,.33,.33,-.12,.13)
voice('N05',0,70.14,1.055,.56,'book')
musicclip('U02',cues['book']-.14,89.68,89.68+pos-cues['book']+.3,.58,.72,-23.1,'IIc')
song('play',33.45,39.96,.17,.53,-.24,.18,-21.4)
voice('N05',72.18,99.96,1.035,.61,'looking')
pos+=.65
musicclip('U02',cues['looking']-.4,188.40-(pos-cues['looking']+.8),188.4,.7,.38,-22.9,'IId')
voice('N06',0,51.82,1.018,.69,'worlds')
musicclip('U03',cues['worlds']-.34,0,pos-cues['worlds']+.63,.58,1,-23.2,'III')
song('invitation',20.23,27.29,.32,.69,.0,.12)
song('bow',54.2,59.84,.52,.38,.42,.58,-21.4)
cue('end')
print('Duration',pos,'C01',sum(e['out_s']-e['in_s'] for e in edl if e['src']=='C01'))
n=round(np.ceil(pos*30)*R/30)
vox=np.zeros((n,2),'f');bed=np.zeros_like(vox);fg=np.zeros_like(vox)
for at,v in spoken:vox[samp(at):samp(at)+len(v)]+=v
for at,m,k in music:
    dest=bed if k.startswith('U') else fg
    dest[samp(at):samp(at)+len(m)]+=m
# Lookahead sidechain keyed to speech. Smooth the music, never gate it.
def side(a):
    power=np.mean(a[:n//480*480].reshape(-1,960)**2,axis=1)
    key=maximum_filter1d(10*np.log10(1e-10+power),size=42,origin=5)
    return gaussian_filter1d(np.clip((key+51)/24,0,1),12)
key=np.maximum(side(vox),side(fg))
gain=db(-9.3*key)
bed*=np.interp(np.arange(n),np.arange(len(gain))*480,gain)[:,None]
# Keep the answer quiet under the long pauses in the family passage.
family=slice(samp(cues['alpha']+17),samp(cues['encounter']))
bed[family]*=db(-1.5)
print('speech, bed, interludes RMS',*(round(meter(a[a!=0]),2) for a in (vox,bed,fg)))
mix=vox+bed+fg
def lufs(audio):
    args=['ffmpeg','-hide_banner','-nostats','-f','f32le','-ar','48000','-ac','2','-i','-','-af','loudnorm=print_format=json','-f','null','-']
    r=subprocess.run(args,input=audio.tobytes(),stderr=subprocess.PIPE)
    return json.JSONDecoder().raw_decode(r.stderr.decode(errors='ignore').split('[Parsed_loudnorm')[-1].split(']',1)[1].strip())[0]
pre=lufs(mix)
mix*=db(-15.9-float(pre['input_i']))
peak=maximum_filter1d(np.abs(mix).max(1),size=1681)
lim=np.minimum(1,db(-2.05)/np.maximum(peak,1e-6))
lim=gaussian_filter1d(lim[::48],5)
mix*=np.interp(np.arange(n),np.arange(len(lim))*48,lim)[:,None]
sf.write('delivery/The Handholds.wav',mix,R,subtype='PCM_24')
words.sort(key=lambda w:w['start'])
assert len([x for x in words if x['src']=='C01'])==34 or sum(x['src']=='C01' for x in words)==len(W['C01'])
for name,obj in [('words',words),('cues',cues),('edl',edl),('meter',dict(pre=pre,final=lufs(mix),min_gain=float(lim.min())))]:
    Path('work/'+name+'.json').write_text(json.dumps(obj,indent=1))
print(cues)
print(Path('work/meter.json').read_text())

