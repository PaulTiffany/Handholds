"""Build an accessible transcript, verify verbal coverage and preserve the editorial decisions."""
from pathlib import Path
import csv,json,itertools,re
from captions import words,stamp
D=Path('delivery')
meta=json.loads(Path('work/inputs.json').read_text('utf8'))
copy=[]
def normalize(t):return re.sub(r'[^A-Za-z0-9]','',t.lower())
for row in meta:
    src=row['asset']
    if src[0]=='U':continue
    expected=row['metadata']['lyrics-eng']
    if src[0]=='C':
        expected=re.sub(r'\[[^]]*\]','',expected)
    if src=='N01':
        repaired=expected.splitlines()[-1].strip()
        expected=expected[:-len(repaired)] if expected.strip()==expected else expected.strip()[:-len(repaired)]
        assert repaired=='In pursuing that question together, we had recovered mathematics that humanity already possessed, and learned to put it to consequential use.'
    actual=' '.join(w['text'] for w in words if w['src']==src)
    assert normalize(actual)==normalize(expected),(src,actual,expected)
    copy.append(f'{src}  {len(actual.split())} words verified against source metadata')
print(*copy,sep='\n')
script=['# The Handholds','What We Built Together in 2026  \nPaul Carver Tiffany III · BGI Commons · December 18, 2026','Narration performed using Paul Tiffany’s authorized synthetic voice. The sung lines are from *Six Miniatures*.']
labels={('N01',1):'June · Chalked',('N01',9):'July · Bellman shadow pricing',('N02',1):'A concert of models',('N03',1):'August · AlphaClaw',('N03',4):'The encounter',('N04',1):'Chad and the grace',('N05',1):'September · StickerBook',('N05',14):'What we built together',('N06',1):'An invitation to 2027'}
for (src,p),ws in itertools.groupby(words,lambda w:(w['src'],w['p'])):
    if (src,p)==('N02',1):script.append('**01:21 · On screen, over instrumental music**\n\n'+repaired)
    if (src,p)==('N03',6):
        script.append('*The Team 13 archive lists Derek Tiffany, Sheila and Paul Carver Tiffany III. Alongside the Constitution, Sheila Tiffany’s August 17 recommendations appear, as reported by Paul. She proposed page numbers, no aphorisms and an eighth-grade reading level.*')
    if (src,p)==('N03',7):
        script.append('*Derek Tiffany’s diagram and a silent excerpt from the film he narrated and edited appear. A passage from the August 15 AlphaClaw and Docent Wiki follows.*')
    if (src,p) in labels:script.append('## '+labels[src,p])
    ws=list(ws)
    when=stamp(ws[0]['start'])[3:8]
    script.append('**'+when+(' · Sung' if src=='C01' else '')+'**  \n'+' '.join(w['text'] for w in ws))
    if (src,p)==('N03',8):script.append('*Piano and strings. Three lines, one for each family member, meet.*')
    if (src,p)==('N05',13):script.append('*Instrumental passage with scenes from I’m Upping My P(HOP).*')
(D/'Transcript.md').write_text('\n\n'.join(script)+'\n','utf8')
Path('work/verbal-check.txt').write_text('\n'.join(copy)+'\nN01 21-word paragraph verified separately for on-screen reading.\n')

