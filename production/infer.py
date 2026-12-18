"""Offline acoustic pass. Use ../nobody/.venv/Scripts/python and existing weights."""
from ingest import *
import os,itertools
os.environ['TORCH_HOME']=str(Path('../nobody/.cache/torch').resolve())
import torch,torchaudio
torch.set_num_threads(5)
pipe=torchaudio.pipelines.WAV2VEC2_ASR_BASE_960H
vocab=pipe.get_labels()
net=pipe.get_model().eval()
with torch.inference_mode():
    for k,f in sources().items():
        a=read_audio(f,16000,1).flatten()
        preds=[]
        for j in range(0,len(a),16000*16):
            j0=max(0,j-16000)
            x=torch.tensor(a[j0:j+16000*17])
            if len(x)<1000:continue
            z=net(x[None])[0][0].log_softmax(-1).numpy()
            i=(j-j0)//320
            preds.append(z[i:i+800])
        p=np.vstack(preds)
        np.save('work/'+k,p)
        transcript=''.join(vocab[t] for t,_ in itertools.groupby(p.argmax(axis=1)) if t).replace('|',' ')
        Path('work/'+k+'-ctc.txt').write_text(transcript)
        print(k,transcript[:2000],flush=True)

