"""Independent acoustic check after editing. Compare high-confidence repeated
CTC character peaks in the master to mapped source peaks, rejecting music."""
from ingest import *
import os
os.environ['TORCH_HOME']=str(Path('../nobody/.cache/torch').resolve())
import torch,torchaudio
torch.set_num_threads(4)
net=torchaudio.pipelines.WAV2VEC2_ASR_BASE_960H.get_model().eval()
a=read_audio('delivery/The Handholds.wav',16000,1).flatten()
preds=[]
with torch.inference_mode():
    for j in range(0,len(a),16*16000):
        s=max(0,j-16000)
        z=net(torch.tensor(a[s:j+17*16000])[None])[0][0].log_softmax(-1).numpy()
        start=(j-s)//320
        preds.append(z[start:start+800])
p=np.vstack(preds)
np.save('work/post.npy',p)
results=[]
for k in sources():
    if k.startswith('U'):continue
    a=np.load('work/'+k+'.npy')
    dif=[]
    for event in json.load(open('work/edl.json')):
        if event['src']!=k: continue
        for i in range(int(event['in_s']*50),int(event['out_s']*50)):
            if i>=len(a):continue
            l=int(a[i].argmax())
            if l<2 or a[i,l]<-0.1:continue
            dest=event['start']+(i/50-event['in_s'])/event['rate']
            j=round(dest*50)
            matches=np.where(p[max(0,j-8):j+9,l]>-.28)[0]+max(0,j-8)
            if not len(matches): continue
            ix=min(matches,key=lambda m:abs(m-j))
            dif.append((ix/50-dest)*1000)
    result=dict(id=k,peaks=len(dif),median_ms=float(np.median(dif)),abs_p95_ms=float(np.percentile(np.abs(dif),95)))
    results.append(result)
    print(result,flush=True)
Path('work/sync.json').write_text(json.dumps(results,indent=2))

