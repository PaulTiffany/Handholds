"""CTC monotone Viterbi, followed by attack/release and listening corrections."""
from ingest import *
import re
vocab="-|ETAONIHSRDLUMWCFGYPBVK'XJQZ"
def align(k):
    phrases=list(csv.DictReader(open('timing/'+k+'_paragraphs.tsv',encoding='utf8'),delimiter='\t'))
    ws=[]
    for i,p in enumerate(phrases):
        if k=='N01' and i==19: break
        s=p['text']
        if k=='N05':s=s.replace('surrender that','surrender the… that').replace('and what we','and what… what we')
        for w in s.split():
            ws.append(dict(t=w,p=i+1))
    P=np.load('work/'+k+'.npy')
    if k=='N01':P=P[:4060]
    lab=[0];refs=[None];prior=[-1]
    for i,w in enumerate(ws):
        p=phrases[w['p']-1]
        if i:lab.extend([1,0]);refs.extend([None,None]);prior.extend([-1,-1])
        clean=re.sub("[^A-Z']","",w['t'].replace('2027','TWENTYTWENTYSEVEN').upper())
        for c in clean:
            lab.extend([vocab.index(c),0]);refs.extend([i,None]);prior.extend([w['p']-1,-1])
    st=np.array([float(phrases[j]['start_s']) if j>=0 else -1 for j in prior])
    en=np.array([float(phrases[j]['end_s']) if j>=0 else 999 for j in prior])
    L=len(lab)
    lab=np.array(lab)
    skip=(lab!=0)&(lab!=np.roll(lab,2))
    prev=np.full(L,-1e9);prev[0]=0
    history=np.empty((len(P),L),np.int8)
    for j,p in enumerate(P):
        choices=np.vstack((prev,np.r_[-1e9,prev[:-1]],np.where(skip,np.r_[-1e9,-1e9,prev[:-2]],-1e9)))
        history[j]=choices.argmax(0)
        prev=choices.max(0)+p[lab].clip(-12,0)-np.maximum(0,np.maximum(st-j/50,j/50-en)-.25)*5
    node=L-2+prev[-2:].argmax()
    spans=[[] for w in ws]
    for j in range(len(P)-1,-1,-1):
        if refs[node]!=None:spans[refs[node]].append(j*.02+.0125)
        node-=history[j,node]
    for i,(w,sp) in enumerate(zip(ws,spans)):
        start=max(0,min(sp)-.052)
        if i and start-ws[i-1]['e']<.095:
            start=ws[i-1]['e']=round((min(sp)+max(spans[i-1]))/2-.009,3)
        w.update(s=round(start,3),e=round(min(len(P)/50,max(sp)+.093),3))
    return ws
def cantata():
    # Joined subwords. Listening corrections for held vowels, release consonants and ensemble rubato.
    lines=['One voice need not be every voice.', 'Leave a little room to be wrong.', 'A good team leaves handholds for other people.', 'Leave a handhold for another.', 'Come build with us.']
    t=list(csv.DictReader(open('timing/cantata.tsv',encoding='utf8'),delimiter='\t'))
    starts=[float(r['start_s']) for r in t if r['token'] not in ['hold','s']]
    ends=[9.26,14.51,19.57,23.69,26.74]
    out=[]
    for p,line in enumerate(lines):
        for i,w in enumerate(line.split()):
            s=starts.pop(0)
            out.append(dict(t=w,p=p+1,s=s,e=ends[p] if i==len(line.split())-1 else starts[0]))
    assert not starts
    return out
if __name__=='__main__':
    words={k:align(k) for k in sources() if k.startswith('N')}
    words['C01']=cantata()
    for k,ws in words.items():
        print(k, ' '.join(str(w['p'])+'='+str(round(w['s'],2)) for i,w in enumerate(ws) if not i or w['p']!=ws[i-1]['p']))
        print(' '.join('%s %.2f-%.2f'%(w['t'],w['s'],w['e']) for i,w in enumerate(ws) if w['e']-w['s']>1 or w['e']-w['s']<.045 or i==len(ws)-1 or (k=='N05' and w['p'] in [6,13,16,17])))
    Path('work/aligned.json').write_text(json.dumps(words,indent=1))

