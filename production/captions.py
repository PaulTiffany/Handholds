"""Author captions from the aligned cut, keeping phrases and musical lines intact."""
from pathlib import Path
import json,csv,itertools,re
D=Path('delivery')
words=json.load(open('work/words.json'))
# Word boundaries at which to change cues (one-based counts within a paragraph).
div={
'N01':{2:[5],3:[5,9],4:[7,14],5:[11],7:[8],9:[5],10:[6],11:[5],13:[9]},
'N02':{1:[11],3:[6,12],4:[8]},
'N03':{1:[4,11],3:[7],5:[3,10],6:[6,14],7:[8],8:[4]},
'N04':{1:[2],3:[4,8],10:[5]},
'N05':{1:[2],4:[9],6:[6,11,19],8:[6],9:[5],10:[4],12:[6],13:[5,13,19],14:[5],15:[8,16],16:[2]},
'N06':{1:[8,14],2:[4,11],3:[5,12],4:[8],7:[6,12]}}
def stamp(s,sep=','):
    ms=round(1000*s)
    return '%02d:%02d:%02d%s%03d'%(ms//3600000,ms//60000%60,ms//1000%60,sep,ms%1000)
def wrap(group):
    txt=' '.join(w['text'] for w in group)
    manual={
    'we built a little drawing board called Chalked.':4,
    "but the eraser for a person's mark stayed with people.":7,
    'Localhost was our ethical starting point.':2,
    'we wanted to ask who had the authority to decide what happened there.':8,
    'Claude concluded that our investigation of FabricPC had failed.':3,
    'we built a proprioceptive layer for Omega,':5,
    'without confusing its capacities with its authority.':4,
    'through which people with very different technical capacities':3,
    'because of what doing them allows us to become.':5,
    'In 2027, I\'d like to explore interoperable worlds,':5,
    'where people and artificial intelligences can':2,
    'without correctly accounting for the future opportunities it would cost us.':4}
    if txt in manual:
        j=manual[txt]
        return ' '.join(txt.split()[:j])+'\n'+' '.join(txt.split()[j:])
    if len(txt)<=42:return txt
    choices=[]
    for i in range(1,len(group)):
        left=' '.join(w['text'] for w in group[:i])
        right=' '.join(w['text'] for w in group[i:])
        score=abs(len(left)-len(right))
        if left.endswith(('.',',',';','!','?')):score-=16
        if left.split()[-1].lower() in ('the','a','of','to','their','our','and','in','at','for'):score+=11
        if right.split()[0].lower() in ('that','to','and','but','without','with','which','where'):score-=4
        choices.append((score+20*max(0,len(left)-41,len(right)-41),left+'\n'+right))
    return min(choices)[1]
captions=[]
for (src,p),ws in itertools.groupby(words,lambda a:(a['src'],a['p'])):
    ws=list(ws)
    edges=[0]+div.get(src,{}).get(p,[])+[len(ws)]
    for i,j in zip(edges,edges[1:]):
        g=ws[i:j]
        line=wrap(g)
        if src=='C01':line='♪ '+line+' ♪'
        captions.append([g[0]['start'],g[-1]['end'],line])
# N01's missing paragraph is printed on screen. Never present it as spoken.
for start,end,note in [(0,3.37,'[Strings play a short, rising figure.]'),(81.14,88.69,'[Instrumental music]'),(168.95,175.43,'[Strings give way to a piano.]'),(270,276,'[Piano and strings]'),(347.07,352.46,'[The ensemble resolves.]')]:
    captions.append([start,end,note])
captions.sort()
for entry in captions:
    if entry[2]=='Bellman.':entry[0]-=.12
    if entry[2].startswith('We worked to make'):entry[0]-=.09
    if entry[2].startswith('through which people'):entry[0]+=.04
lines=[]
for i,(s,e,label) in enumerate(captions):
    nexts=captions[i+1][0] if i+1<len(captions) else 352.94
    end=min(nexts-.065,max(s+1.04,e+.36))
    if nexts-end<.24:end=nexts-.066
    assert s<end
    if end-s<.9 or len(label)/(end-s)>26 or max(map(len,label.splitlines()))>43:print(i+1,round(s,2),round(end-s,2),label.replace('\n','/'))
    lines.append(f'{i+1}\n{stamp(s)} --> {stamp(end)}\n{label}')
(D/'English captions.srt').write_text('\n\n'.join(lines)+'\n\n','utf8')
with (D/'Word timings.csv').open('w',newline='',encoding='utf-8-sig') as f:
    out=csv.writer(f)
    out.writerow(['word','master_start_s','master_end_s','source','paragraph','source_start_s','source_end_s'])
    for w in words:out.writerow([w[k] for k in ('text','start','end','src','p','at','to')])
print(len(words),'words,',len(lines),'cues')

