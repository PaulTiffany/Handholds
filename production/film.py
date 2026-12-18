"""The Handholds — shot score. Times reference delivery/The Handholds.wav.
One function per shot or sustained passage. Transitions dissolve INTO a shot."""
from stage import *
import bisect
import soundfile as sf
@lru_cache(1)
def dynamics():
    # Four quiet point lights follow the actual mix in four registers.
    from scipy.ndimage import gaussian_filter1d
    y,_=sf.read('delivery/The Handholds.wav',dtype='float32')
    x=y.mean(axis=1)
    e=np.abs(np.fft.rfft(x[:len(x)//1600*1600].reshape(-1,1600)*np.hanning(1600),axis=1))[:,:126]
    e=np.stack([np.sqrt(np.mean(e[:,a:b]**2,axis=1)) for a,b in [(3,8),(8,15),(15,31),(31,120)]],axis=1)
    norm=gaussian_filter1d(e,1.5,axis=0)
    return np.clip(norm/np.percentile(norm,94,axis=0),0,1.4)
shots=[]
def shot(start,name,fade=.34):
    def register(f):
        shots.append((start,name,fade,f));return f
    return register
def sung(s,t,p,x,y,size,col,active):
    ws=[w for w in words if w['src']=='C01' and w['p']==p]
    line=' '.join(w['text'] for w in ws)
    sz=min(size,int(1660/measure(line,size,'it')*size))
    cur=x-measure(line,sz,'it')/2
    vis=step(t,ws[0]['start']-.38,ws[0]['start']+.04)
    for w in ws:
        txt=w['text']
        width=measure(txt,sz,'it')
        a=step(t,w['start']-.055,w['start']+.095)
        u=step(t,w['start']-.03,w['end'])
        s.text(txt,cur,y,sz,col,'it',a=vis*.68)
        s.text(txt,cur,y-5*a,sz,active,'it',a=a*vis)
        if w['start']<=t<w['end']+.22:
            s.dot(cur+width*u,y+24-8*sin(u*pi),6,active,vis*(1-step(t,w['end'],w['end']+.22)))
        cur+=width+measure(' ',sz,'it')
def tracks(s,t,y=668,h=1,amp=1,opacity=1,light=False,count=4):
    for j,col in enumerate(([BLUE,RUST,'be9038',INK] if light else [CY,RED,GOLD,LIL])[:count]):
        def Y(x):
            return y+h*(j-(count-1)*.5)*49+amp*(86*sin(x*.004+j*1.83-t*.97)+46*sin(x*.007+j*.9+t*.62))
        ps=[(x,Y(x)) for x in range(-12,1944,8)]
        s.path(ps,col,2.8,opacity*.78)
        for d in range(6):
            x=(t*(86+19*j)+j*134+d*390)%2340-65
            amp0=dynamics()[min(round(t*30),len(dynamics())-1),j]
            s.dot(x,Y(x),5+j*1.3+float(amp0)*5,col,opacity)
            if d%2==1:
                s.dot(x,Y(x),16+float(amp0)*21,col,opacity*.31,2)
                s.dot(x,Y(x),12+float(amp0)*13,col,opacity*.1)
def faceart(s,t):
    j=step(t,.2,3.8)
    s.art('ch/handholds',1089,0,831,1080,zoom=1.1-.10*j,fx=.25,fy=.04)
def original(s,name,t):
    s.art(video(name)(t))
@shot(0,'Overture / The Handholds',0)
def titles(s,t,v,u):
    s.bg('fbfaf5')
    faceart(s,t)
    s.cap('BGI COMMONS    /    OMEGA BUILDERS',113,174,BLUE,sz=26,tracking=3)
    s.text('The',121,418,154,INK,'it')
    s.text('Handholds',106,607,211,INK,'ser',a=.86+.14*step(t,0,.54),mx=945)
    s.trace(120,662,1082,657,step(t,.1,1.95),BLUE,6)
    s.trace(118,678,670,677,step(t,.72,2.38),RUST,3)
    s.text('What We Built Together in 2026',119,769,53,INK,'sans',a=step(t,.35,1.1))
    s.text('A film by Paul Carver Tiffany III',119,947,43,BLUE,'it',a=step(t,.75,1.55))
@shot(3.45,'Who holds the eraser?',.32)
def eraser(s,t,v,u):
    s.bg('242a32')
    s.art('term/04',0,0,1920,1080,zoom=1.06+.04*u,fy=.24)
    s.rect(0,0,1920,1080,DARK,.12)
@shot(5.54,'June / Back to the Drawing Board',.24)
def june(s,t,v,u):
    s.bg();s.cap('June 2026',960,103,CY,'c')
    s.art(video('chalk')(1.18+v*.7),167,156,1586,792,zoom=1.105+.012*u)
    s.text('Back to the Drawing Board',960,1010,48,WHITE,'it','c')
@shot(8.68,'Chalked / local contract test',.28)
def drawing(s,t,v,u):
    s.bg('25313a')
    s.art(video('board')(min(7.78,v*.97)),30,35,1860,965,'in')
    s.cap('Chalked',99,118,WHITE,sz=35)
    s.cap('Local demo   /   simulated agents',1815,118,MUT,'r',24,tracking=2)
    if t<13.45:
        s.text('A person draws in cyan.',110,937,63,CY,'ser',a=1-step(t,13.2,13.45))
        s.text('The agents answer in color.',1810,936,56,GOLD,'it','r',a=step(t,10.6,11.2)*(1-step(t,13.2,13.45)))
    else:
        s.text('agentErase(humanMark)',135,930,50,WHITE,'mono',a=step(t,13.45,13.9))
        s.text('false',827,930,56,CY,'mono',a=step(t,13.97,14.14))
        s.text('The mark stays.',1777,936,70,WHITE,'it','r',a=step(t,14.35,14.92))
@shot(17.0,'A successful write?',.38)
def write(s,t,v,u):
    s.bg()
    s.cap('Chalked    /    Sprint brief',118,152,CY)
    s.text('“Your write tools report',109,344,105)
    s.text('SUCCESS',110,474,111,GOLD,'ser')
    s.text('even when the write failed.”',110,595,105)
    s.trace(110,495,549,491,step(t,19.5,20.5),GOLD)
    for i in range(10):
        y=724+i*18
        l=(455+sin(i*7)*168)
        s.line(116,y,116+l*step(t,17+.1*i,17.45+.1*i),y,MUT,7,.79)
        s.line(782,y,782+l*step(t,19.3+.09*i,19.6+.09*i),y,CY if i<3 else RED,7,1 if i<3 else .18*(1-step(t,20.7,22.4)))
    s.text('Read the bytes back.',1803,924,57,WHITE,'it','r',a=step(t,22.04,22.66))
    s.source('SPRINT_BRIEF.md',115)
@shot(25.28,'The contract, running locally',.26)
def contract(s,t,v,u):
    s.bg()
    s.cap('Chalked    /    Phase zero',115,135)
    s.art(video('board')(6.21+min(v*.56,2.72)),105,200,970,650,'in')
    s.text('A human erases',1150,405,76)
    s.text('one mark.',1150,498,80,CY,'it')
    a=step(t,28.44,29.04)
    s.text('Its dependent replies',1155,667,53,WHITE,'sans',a=a)
    s.text('disappear with it.',1155,733,53,WHITE,'sans',a=a)
    s.source('localhost   /   browser demonstration')
    s.dot(241,531,14+85*step(v,2.72,3.34),CY,step(v,2,2.5)*(1-step(v,2.95,3.5)),4)
@shot(32.49,'The Terms',.44)
def terms(s,t,v,u):
    s.bg('26323c')
    s.art('shot/deck_eraser',zoom=1.035+.13*u,fy=.48)
@shot(38.02,'The Terms / Open, alive, yours',.52)
def termart(s,t,v,u):
    s.bg('272b32')
    s.art('term/06',730,0,1190,1080,zoom=1.02+.135*u)
    s.cap('The Terms',98,236,WHITE)
    s.text('Who gets',93,481,119)
    s.text('to decide?',95,622,133,CY,'it')
    s.trace(96,680,610,680,step(t,39,40.4),CY,4)
@shot(44.03,'July / Compitum',.36)
def july(s,t,v,u):
    s.bg()
    s.cap('July 2026    /    BGI Open Build',113,157,GOLD)
    for j in range(12):
        pts=[(i*22,835-j*8-324*step(i,30+2*j,84-.6*j)+12*sin(j*.4+i*.23+t)) for i in range(89)]
        s.path(pts,CY if j%3 else GOLD,2,.58)
        k=(u*60+2*j)%87;p=pts[int(k)];s.dot(p[0],p[1],6,GOLD)
    s.text('Bellman',104,379,165)
    s.text('Shadow Pricing',105,522,149,GOLD,'it')
    s.text('Compitum    /    FabricPC',112,973,43,WHITE,'sans')
@shot(49.51,'Price meets action / original Open Build film',.32)
def defect(s,t,v,u):
    original(s,'bell',16.08+v*1.45)
@shot(54.52,'Seven tranches',.38)
def correction(s,t,v,u):
    s.bg()
    s.cap('Compitum    /    The investigation',104,143,GOLD)
    for j,name in enumerate(['1','2','3','4','5','6','6.5','7']):
        x=175+j*224
        a=.26+.74*step(v,.2*j,.2*j+.28)
        col=GOLD if j==6 else MUT
        s.line(x,516,x,580+j*9,col,3,a)
        s.text(name,x,489,76,col,'ser','c',a)
        s.dot(x,580+j*9,9,col,a)
        if j:s.line(x-224,580+(j-1)*9,x,580+j*9,col,3,a)
    s.text('Seven tranches of experiments',112,316,90)
    s.text('6.5',110,885,86,GOLD,'it',a=step(v,1.34,1.88))
    s.text('The price of a choice',293,885,78,WHITE,'ser',a=step(v,1.47,2.0))
@shot(58.22,'Bellman / the future we give up',.25)
def bellman(s,t,v,u):
    s.bg()
    s.text('Bellman',960,227,145,WHITE,'ser','c')
    s.cap('What does an action cost?',960,333,GOLD,'c',33)
    for i,(label,name,col) in enumerate([('Future value','before acting',CY),('Future value','after acting',GOLD)]):
        x=519+881*i
        a=step(t,59.25+2.09*i,59.88+2.09*i)
        s.text(label,x,605,100,col,'ser','c',a)
        s.text(name,x,700,82,WHITE,'it','c',a)
        s.trace(x-229,760,x+229,760,step(t,60+2.09*i,60.65+2.09*i),col)
    s.line(914,608,1006,608,WHITE,8,step(t,61.05,61.59))
    s.text('The difference is the opportunity cost.',960,924,61,MUT,'sans','c',step(t,62.4,62.9))
@shot(64.8,'6.5 / measured regret',.25)
def exact(s,t,v,u):
    s.bg()
    s.cap('Tranche 6.5    /    tested environment',112,155,GOLD)
    s.text('Online regret',102,334,116)
    s.text('Lower is better',1774,321,51,MUT,'it','r')
    for j,(label,val,col) in enumerate([('Frozen pacing','1.829',GOLD),('Exact belief with the corrected charge','0.000',CY)]):
        y=509+j*226
        s.text(label,116,y,54,WHITE,'sans')
        s.text(val,1774,y,83,col,'ser','r',step(v,.3+j*.48,.6+j*.48))
        s.line(120,y+52,1777,y+52,'496074',3)
        value=step(v,.12,.91)*(1 if j==0 else 1-step(v,.58,1.71))
        s.line(120,y+52,120+1655*value,y+52,col,17)
        s.dot(120+1655*value,y+52,16,col)
    s.source('Compitum   /   experiments/fabricpc/FINAL_SYNTHESIS.md')
@shot(68.47,'The next question / certified states',.3)
def gate(s,t,v,u):
    s.bg('0d0e0c')
    s.art('boundary',72,16,1776,952,'in',zoom=1+.017*u)
    s.source('BGI Open Build    /    Compitum    /    Tranche 7',122,1015,GOLD)
@shot(72.76,'Tranche 7 / the harder test',.27)
def pilot(s,t,v,u):
    s.bg()
    s.cap('Tranche 7   /   Belief-sensitive pilot',108,150,GOLD)
    s.text('How much of the gap did each recover?',103,322,94,WHITE,'ser',mx=1720)
    for i,(label,n,col) in enumerate([('Ridge regression',1,CY),('FabricPC',.154,GOLD)]):
        y=540+i*187
        s.text(label,114,y,60,WHITE,'sans')
        s.line(650,y-18,1490,y-18,'334756',31)
        s.line(650,y-18,650+840*n*step(v,.12+.36*i,1.16+.36*i),y-18,col,31)
        s.text(['100%','15.4%'][i],1798,y,75,col,'ser','r',step(v,.8+.36*i,1.33+.36*i))
    s.text('Ridge tied the oracle.',110,892,60,CY,'it',a=step(v,1.3,1.86))
    s.text('FabricPC missed the gate.',1738,892,60,GOLD,'it','r',step(v,3.77,4.31))
    s.source('Compitum   /   experiments/fabricpc/FINAL_SYNTHESIS.md')
@shot(79.73,'Paul / recovering the mathematics',.61)
def reading(s,t,v,u):
    s.bg()
    tracks(s,t,855,1,.56,.59)
    s.cap('Paul Carver Tiffany III',149,175,GOLD,sz=25)
    for j,txt in enumerate(['In pursuing that question together,','we had recovered mathematics','that humanity already possessed,','and learned to put it to consequential use.']):
        a=step(t,80.78+j*.81,81.4+j*.81)
        s.text(txt,147,323+109*j+18*(1-a),90 if j!=1 else 99,CY if j==1 else WHITE,'it' if j==1 else 'ser',a=a,mx=1650)
@shot(88.74,'Two verdicts / the proof film',.45)
def verdict(s,t,v,u):
    original(s,'bell',66.19+v*1.07)
@shot(95.83,'A concert of models',.43)
def orchestra(s,t,v,u):
    s.bg()
    tracks(s,t,679,1.25,.35+.65*step(v,1.54,4),.94,count=1+sum(t>a for a in (98.65,99.13,101.18)))
    s.text('A concert of models',105,313,143,WHITE,'ser',a=step(t,97.5,98.75))
    s.cap('FabricPC',111,142,GOLD)
    for at,x,txt,c in [(98.5,425,'Ridge',CY),(99.03,611,'Bellman',LIL),(101.1,895,'Human judgment',RED)]:
        s.cap(txt,x,142,c,a=step(t,at,at+.49))
    for j,(at,txt) in enumerate([(106.8,'inherit'),(107.62,'contribute'),(108.76,'pass on')]):
        s.text(txt,128+j*552,948,93,[GOLD,CY,WHITE][j],'it',a=step(t,at,at+.3))
@shot(109.63,'Six Miniatures / Concert',.5)
def chorus(s,t,v,u):
    s.bg()
    tracks(s,t,745,1,.9+.62*step(v,5,8),.94)
    tracks(s,t+1.5,750,1,1.3,.18)
    s.cap('Six Miniatures',960,163,GOLD,'c',26)
    sung(s,t,1,960,432,115,WHITE,CY)
    for i in range(18):
        q=step(t,116.18+i*.103,116.48+i*.103)
        s.dot(275+80*i,635-237*q+58*sin(i*.6+t),q*5,GOLD,.8)


@shot(119.07,'August / AlphaClaw',.42)
def alpha(s,t,v,u):
    s.bg('f8f4eb')
    tracks(s,t,827,.8,.54,.71,True)
    s.cap('August 2026    /    HyperSprint 1',104,175,BLUE,sz=26)
    s.text('AlphaClaw',91,495,187,INK)
    s.text('A sensory boundary for Omega',108,609,62,BLUE,'it')
    s.window('crab',1426,523,380+22*u,1.04)
@shot(122.38,'Perceive once / Derek Tiffany',.33)
def sense(s,t,v,u):
    s.bg('070d14')
    s.cap('AlphaClaw    /    One image, eight reasoning steps',100,111,WHITE,sz=27)
    s.art(video('alpha')(13.44+v*1.64),109,172,1704,853,'in')
    s.source('Derek Tiffany   /   AlphaClaw overview film',101,1013)
@shot(130.19,'V3-B / measured cost',.29)
def economics(s,t,v,u):
    s.bg('091521')
    s.cap('AlphaClaw    /    Qwen provider comparison',110,151)
    s.text('Cost versus repeated perception',102,339,109,mx=1700)
    for i,(label,value,col) in enumerate([('1 reasoning step','2.7% more',RED),('8 reasoning steps','37.1% less',CY)]):
        x=505+900*i
        s.text(label,x,540,57,WHITE,'sans','c')
        s.text(value,x,751,139,col,'ser','c',step(t,130.71+i*1.09,131.32+i*1.09))
    s.line(966,461,966,805,MUT,2,.4)
    s.source('V3-B   /   OpenRouter receipts   /   direct model comparison outside OmegaClaw',113,971)
@shot(136.17,'The archive / Team 13',.51)
def archive(s,t,v,u):
    s.bg('f4f0e6')
    s.card('team',100,94-134*u,1720,1214,-1.45,fit='in')
@shot(139.61,'The roster / Team 13',.51)
def roster(s,t,v,u):
    s.bg('f7f4e9')
    s.cap('BGI Commons    /    HyperSprint 1    /    Team 13',111,150,BLUE,sz=28)
    s.text('AlphaClaw',109,323,122,INK)
    s.text('August 2026',1799,311,62,BLUE,'it','r')
    s.shadow(107,416,1706,336)
    s.art('roster',107,416,1706,336)
    for at,y,n,col in [(140,596,100,RUST),(142.1,481,227,BLUE),(145.16,709,316,INK)]:
        s.trace(143,y,143+n,y,step(t,at,at+.52),col,4)
    s.text('Derek Tiffany    /    Sheila Tiffany    /    Paul Carver Tiffany III',963,898,47,INK,'sans','c',step(t,144.3,145.05))
    s.source('bgicommons.org/teams/13',110,1006,BLUE)
@shot(146.77,'Sheila / reading the Constitution',.56)
def sheila(s,t,v,u):
    s.bg('f0e7d5')
    s.card('constitution',-69+59*u,131-112*u,911,1179,-4.4,fit='in')
    s.cap('17 August 2026',967,157,RUST,sz=27)
    s.text('Sheila Tiffany',957,302,113,INK)
    s.text('Her proposals for the Constitution',960,390,55,INK,'it')
    for i,(line,at) in enumerate([('Page numbers.',147.76),('No aphorisms.',149.16),('Eighth-grade reading level.',150.45)]):
        y=555+i*135
        a=step(t,at,at+.47)
        s.dot(984,y-19,8,RUST,a)
        s.text(line,1020+21*(1-a),y,68,INK,'ser',a=a,mx=838)
    s.trace(962,904,1669,904,step(t,151.18,152.35),RUST,4)
    s.text('As reported by Paul Tiffany',961,980,40,INK,'sans',a=step(t,151.8,152.6))
@shot(155.05,'Derek / showing the work',.61)
def derek(s,t,v,u):
    s.bg()
    s.cap('AlphaClaw    /    Overview film',99,138,GOLD,sz=27)
    s.text('Derek Tiffany',96,310,96,mx=556)
    s.text('Chief AI architect',99,409,58,GOLD,'it')
    s.text('Diagrams, narration',99,640,52,WHITE,'sans')
    s.text('and film editing',99,704,52,WHITE,'sans')
    s.art('measurement-path',690,212,1158,652,'in',zoom=1+.033*u)
    s.art(video('alpha')(72.3+v*1.28),690,212,1158,652,a=step(v,2,2.57))
    s.text('Multimodal in, symbolic out',1270,918,43,MUT,'it','c')
    s.source('Derek Tiffany & Paul Carver Tiffany III   /   CC BY 4.0   /   excerpt, original audio omitted',98,1011)
@shot(161.62,'The shared notebook / August 15',.69)
def wiki(s,t,v,u):
    s.bg('f5f0e5')
    s.cap('AlphaClaw    /    Contributor Wiki',119,151,BLUE,sz=27)
    s.text('15 August 2026',1800,152,40,INK,'sans','r')
    s.text('“Type or dictate into the',115,392,112,INK)
    s.text('existing sections.',114,522,112,INK)
    s.text('Plain language is fine.”',114,665,128,RUST,'it',a=step(t,162.86,163.79))
    s.trace(122,717,1230,713,step(t,163.53,165.3),RUST,4)
    s.text('AlphaClaw and Docent',119,887,53,INK,'sans')
    s.source('Contributor-Workspace.md   /   Wiki revision 1df625c',121,981,BLUE)
@shot(168.45,'Encounter / three voices',.82)
def family(s,t,v,u):
    s.bg('f5f0e5')
    s.cap('August    /    BGI Commons',960,161,INK,'c',25)
    for i,(name,col) in enumerate([('Sheila',RUST),('Paul',INK),('Derek',BLUE)]):
        x=455+505*i
        s.text(name,x,422,117,col,'it','c',step(v,i*.31,i*.31+.73))
        pts=[]
        q=step(v,.35+.32*i,4.6+.18*i)
        for j in range(int(131*q)):
            z=j/130
            pts.append((x+(960-x)*ease(z)+69*sin(pi*z)*sin(z*2*pi+i*1.7+v*.7),481+312*z))
        if pts:
            s.path(pts,col,4,.84)
            s.dot(*pts[-1],9,col)
    r=step(v,4.17,6.4)
    s.dot(960,793,103*r,BLUE,.8*(1-r),3)
    s.dot(960,793,16*r,INK)
    s.trace(601,812,1319,812,step(v,4.7,6.1),INK,4)
@shot(175.54,'An unlikely philosopher',.21)
def buildchad(s,t,v,u):
    s.bg('edded0')
    s.cap('AlphaClaw    /    Philosophy',108,143,RUST)
    s.art('ch/not-because-yours',830,0,1090,1080,zoom=1.16-.14*u,fx=.68,fy=.32)
    s.text('An unlikely',96,469,123,INK)
    s.text('philosopher',98,602,132,INK,'it')
    s.text('…',110,747,113,RUST,'ser',a=step(t,179.39,180))
@shot(181.14,'Chad',.03)
def chad(s,t,v,u):
    s.bg('efab48')
    s.art('ch/yes',0,0,972,1080,zoom=1.32-.32*pop(v/.42),fy=.25)
    s.text('CHAD',1430,641,237*max(.2,pop((v+.04)/.32)),INK,'heavy','c',mx=824)
@shot(182.38,'Three imperatives',.04)
def truth(s,t,v,u):
    s.bg('fbf0dd')
    for i,(name,txt,at) in enumerate([('fact-not-shame','See.',182.38),('change-mind','Accept.',183.56),('strongest-criticism','Fix.',185.05)]):
        if t<at:continue
        x=29+i*631
        a=pop((t-at)/.29)
        s.art('ch/'+name,x,40+69*(1-a),601,788,zoom=1+.045*u,fy=.22)
        s.text(txt,x+298,984,113,INK,'bold','c',a)
@shot(186.57,'Pride',.06)
def pride(s,t,v,u):
    s.bg('f6f1e4')
    s.art('ch/stop',901,0,1019,1080,zoom=1.17-.15*u,fy=.04)
    s.text('Pride?',103,459,184,INK)
    s.text('Too expensive.',109,661,116,RUST,'it',a=step(v,.35,.61),mx=762)
@shot(188.78,'Discovery',.18)
def mistake(s,t,v,u):
    s.bg('132531')
    s.art('ch/counterexample',0,0,1060,1080,zoom=1.01+.055*u,fy=.13)
    s.text('What if',1160,455,121)
    s.text('I’m wrong?',1159,623,129,GOLD,'it',mx=720)
@shot(191.67,'Room',.23)
def room(s,t,v,u):
    s.bg('f3e8d7')
    s.art('ch/leave-room',1000,0,920,1080,zoom=1.11-.11*u,fy=.19)
    s.text('Leave room.',103,561,143,INK,'it')
    s.trace(113,629,791,633,step(v,.31,2.01),RUST,5)
@shot(194.82,'Fail / slack / handholds',.15)
def three(s,t,v,u):
    s.bg('f6efde')
    for i,(nm,at,txt) in enumerate([('allowed-to-fail',194.82,'Allowed to fail.'),('plan-survives-failure',197.11,'Room for slack.'),('handholds',199.08,'Handholds for others.')]):
        if at>t:continue
        a=pop((t-at)/.49);x=73+i*610
        s.card('ch/'+nm,x,132+78*(1-a),542,690,[-3,1,-2][i],fy=.17)
        s.text(txt,x+268,954,57,INK,'it','c',a,mx=574)
@shot(201.91,'Grace / two hands',.47)
def grace(s,t,v,u):
    s.bg('1c272a')
    s.art('ch/no-defensive-branch',0,0,1034,1080,zoom=1.01+.04*u,fy=.13)
    s.text('The grace',1197,447,116)
    s.text('to make',1197,579,114)
    s.text('mistakes.',1195,721,129,GOLD,'it',a=step(t,204.7,205.42))
@shot(207.01,'Six Miniatures / Grace',.45)
def refrain(s,t,v,u):
    s.bg('faf7ee')
    s.art('ch/handholds',1117,0,803,1080,zoom=1.09-.085*u,fx=.1,fy=.12)
    def line(p,subset,y,size):
        ws=[w for w in words if w['src']=='C01' and w['p']==p][subset]
        x=87
        for w in ws:
            a=step(t,w['start']-.06,w['start']+.12)
            active=RUST if p==2 else BLUE
            s.text(w['text'],x,y-6*a,size,INK,'it',a=.6*step(t,ws[0]['start']-.34,ws[0]['start']+.09))
            s.text(w['text'],x,y-6*a,size,active,'it',a=a)
            x+=measure(w['text']+' ',size,'it')
    line(2,slice(0,4),253,98);line(2,slice(4,None),366,98)
    line(3,slice(0,4),604,93);line(3,slice(4,6),721,93);line(3,slice(6,None),838,93)
    s.trace(93,907,1154,908,step(t,212.54,215.22),BLUE,5)


gestures=json.loads((S/'gestures.json').read_text())
worldnames=['farm','beach','playground','school','space','theater']
friends=['frog','crab','rabbit','robot','astronaut','bird']
def flight(s,t,x,y,sz,rot=0):
    pose=['flight-up','rest','flight-down','rest'][int(t*10)%4]
    s.sprite('bird/'+pose,x,y,sz,rot)
def frog(s,x,y,q,h=175,sz=250):
    # Contact, ballistic flight, and landing. Use the project's hand-authored poses.
    a=clamp((q-.1)/.72)
    pose='rest' if q<0 or q>=.97 else 'crouch' if q<.1 else 'hop' if q<.82 else 'land'
    s.dot(x,y+sz*.33,sz*.18*(1-.36*sin(pi*a)),DARK,.09)
    s.sprite('frog/'+pose,x,y-4*h*a*(1-a),sz,12*(2*a-1)*sin(pi*a))
@shot(215.84,'September / StickerBook',.29)
def sticker(s,t,v,u):
    s.bg('faf2df')
    s.cap('September 2026    /    HyperSprint 2',960,87,BLUE,'c',29)
    s.art('cover',0,128,1920,824,zoom=1.01+.041*u,fy=.21)
    s.text('Chalked   +   AlphaClaw',960,1032,52,INK,'it','c')
@shot(220.17,'StickerBook / captured gestures',.36)
def game(s,t,v,u):
    s.bg('fff6e6')
    pos=v*.929
    s.cap('StickerBook',83,92,BLUE)
    s.cap('Mechanical demo',1835,90,INK,'r',26)
    s.art(video('game')(pos),0,128,1920,824)
    x,y=gestures[min(len(gestures)-1,int(pos*24))]
    if x:
        s.dot(x,128+y,34,WHITE,.66,5)
        s.dot(x,128+y,39,INK,.55,2)
    s.text('Place a sticker. Give it a world.',960,1032,50,INK,'it','c')
@shot(229.39,'Who makes the frog hop?',.27)
def hop(s,t,v,u):
    s.bg('fff4e2')
    s.art('page/farm',0,0,1920,1080,zoom=1+.045*u,fx=.52)
    s.rect(0,0,1920,1080,DARK,.13)
    q=clamp((v-.13)/1.6)
    frog(s,403+1000*q,799,q,273,420)
    s.rect(311,72,1298,194,DARK,.86*step(v,.98,1.56),97)
    s.text('Who makes the frog hop?',958,203,105,WHITE,'ser','c',a=step(v,.98,1.56))
@shot(233.52,'All six worlds',.44)
def worlds(s,t,v,u):
    s.bg('fff5df')
    s.text('A world of their own',960,152,97,INK,'ser','c')
    for j,nm in enumerate(worldnames):
        x=86+591*(j%3);y=225+381*(j//3)
        a=pop((v-.292*j)/.73)
        if a<=0:continue
        yy=y+930*(1-a)
        s.card('page/'+nm,x,yy,557,264,[-1.8,1.5,-1.6,1.6,-1.5,1.4][j],zoom=1+.06*u)
        s.text(nm.capitalize(),x+277,yy+335,44,INK,'sans','c')
        start=2.71+j*.48
        if v>=start:
            z=pop((v-start)/.44)
            s.sprite(friends[j],x+362+13*sin(j+t),yy+177+8*sin(t*2+j),171*z,6*sin(t+j))
    if v>5.96:
        a=(v-5.96)/2.92
        flight(s,t,-178+a*2310,483-174*sin(pi*a)+73*sin(pi*3*a),269,12*sin(t*3))
@shot(242.33,'Pictures. Stickers. Play.',.06)
def pops(s,t,v,u):
    s.bg('fff4df')
    for i,(at,img,lab,col) in enumerate([(242.33,'page/farm','Pictures.',RUST),(242.78,'s/frog','Stickers.',BLUE),(243.22,'page/beach','Play.',INK)]):
        a=pop((t-at)/.27);x=353+i*604
        if a>0:
            s.window(img,x,460,252*a,fx=.37)
            if i==2:s.sprite('crab/claw-up',x,542,259*a)
            s.text(lab,x,858,101,col,'bold','c',a)
@shot(244.02,'Two Omegas / one kernel',.14)
def rules(s,t,v,u):
    s.bg('fff4df')
    part=0 if t<247.7 else 1 if t<251.82 else 2
    s.cap('StickerBook    /    Powered design',97,122,BLUE,sz=28)
    s.art('page/farm',0,686,1920,394,fy=.7)
    if part==0:
        s.text('One agent listens.',91,337,126,INK)
        s.text('Omega LLM',103,473,74,BLUE,'it')
        s.text('Interprets language and replies',105,560,50,INK,'sans')
        s.rect(1190,169,620,269,'ffffff',1,131)
        s.dot(1550,452,31,WHITE);s.dot(1517,510,16,WHITE)
        s.text('Make it fly!',1500,333,88,INK,'it','c',a=step(v,.2,.75))
        s.sprite('bird/alert',1463,788+10*sin(t*4),361)
    elif part==1:
        s.text('Another chooses.',91,337,126,INK)
        s.text('Omega Jev',103,473,74,BLUE,'it')
        s.text('Chooses from actions the host offers',105,560,50,INK,'sans')
        for j,txt in enumerate(['Move','Face','Animate','No action']):
            y=200+114*j
            a=step(t,247.76+j*.22,248.03+j*.22)
            if j==2:s.rect(1210,y-78,506,103,BLUE,step(t,250,250.41),15)
            s.text(txt,1250,y,59,WHITE if j==2 and t>250.2 else INK,'sans',a=a)
        s.sprite('bird',1463,788+10*sin(t*4),361)
    else:
        s.text('The kernel decides.',91,337,126,INK)
        s.text('Deterministic rules',103,473,74,BLUE,'it')
        s.text('Check the proposed action before it runs',105,560,50,INK,'sans')
        q=step(t,253.6,254)
        s.dot(1483,330,142,BLUE,.95,9)
        s.trace(1413,328,1468,381,step(t,253.58,253.77),BLUE,13)
        s.trace(1468,381,1561,249,step(t,253.77,254.04),BLUE,13)
        if t<254.08:s.sprite('bird',1463,788+10*sin(t*4),361)
        else:
            m=clamp((t-254.08)/2.17)
            flight(s,t,1463-850*m,817-70*4*m*(1-m),315,-8)
@shot(256,'Real receipts / P(HOP)',.18)
def proof(s,t,v,u):
    s.bg('fff5e3')
    s.cap('Powered run    /    30 September 2026',960,114,BLUE,'c',27)
    s.art(video('phop')(89.57+v*.744),0,195,1920,707,crop=(0,195,1920,707))
    s.text('Kernel receipts show which moves the host accepted.',960,1001,46,INK,'sans','c')
@shot(261.7,'The child keeps the controls',.29)
def controls(s,t,v,u):
    s.bg('fff5df')
    s.art('page/playground',0,0,1920,792,zoom=1.05)
    s.rect(0,0,1920,792,INK,.16)
    s.rect(101,94,719,118,INK,.92,60)
    s.text('What the child keeps',462,170,61,WHITE,'ser','c')
    p=step(v,0,2.26)
    s.sprite('butterfly/'+('wings-up' if int(v*8)%2 else 'wings-down') if v<2.2 else 'butterfly/rest',349+p*893,487-183*sin(p*pi)+46*sin(p*4*pi),280)
    for i,lab in enumerate(['Stop.','Grab.','Leave.']):
        a=step(t,[262.24,263.74,265.15][i],[262.75,264.25,265.66][i])
        s.text(lab,371+590*i,966,117,[RUST,BLUE,INK][i],'bold','c',a)
    if v>2:
        a=step(v,2,2.5)
        s.dot(1242,487,166,WHITE,a*(1-step(v,5.9,6.9)),5)
    if v>4.45:
        q=(v-4.45)/2.37
        frog(s,360+792*clamp(q),655,q,233,280)
@shot(269.95,'Six Miniatures / Playground',.17)
def dance(s,t,v,u):
    s.bg('fff5df')
    s.text('I’m Upping My P(HOP)',960,133,89,INK,'bold','c')
    s.art(video('phop')(47.29+v*1.132),0,195,1920,705,crop=(0,195,1920,705))
    s.cap('StickerBook    /    September 2026',960,1006,BLUE,'c',29)
@shot(276.2,'What each project afforded the next',.37)
def chain(s,t,v,u):
    s.bg('f8f0df')
    tracks(s,t,592,.65,.92,.75,True)
    for i,(img,label,month) in enumerate([('term/04','Chalked','June'),('boundary','Bellman','July'),('crab','AlphaClaw','August'),('page/farm','StickerBook','September')]):
        a=pop((v-.52*i)/.74);x=288+i*448
        if a<=0:continue
        if i==1:
            s.dot(x,513,193*a,DARK)
            s.c.save()
            s.c.clipPath(sk.Path.Circle(x,513,193*a),True)
            s.art(video('bell')(19.2),x-193,320,386,386,crop=(170,344,1024,632))
            s.c.restore()
        else:s.window(img,x,513,193*a,fx=.34 if i==3 else .5)
        if i==3:s.sprite('frog',x+41,563,184*a)
        s.text(month,x,253,54,BLUE,'it','c',a)
        s.text(label,x,829,70,INK,'ser','c',a)
@shot(281.11,'The community record',.49)
def record(s,t,v,u):
    s.bg()
    s.cap('StickerBook   /   Git history',102,139,CY)
    s.text('26 September 2026',94,320,112)
    s.text('d81b375',108,449,58,GOLD,'mono')
    s.text('Authority kernel and the',110,595,72,WHITE,'ser',mx=1240)
    s.text('OmegaJev bounded-agent experiment',109,686,72,WHITE,'ser',mx=1240)
    s.art('s/robot/wave',1393,221-32*u,441,516,'in',tilt=6*sin(t*2))
    s.source('github.com/PaulTiffany/stickerbook',112,969)
    s.trace(106,775,1250,775,step(t,281.88,284.51),CY,4)
@shot(286.15,'September / the captured run',.36)
def progress(s,t,v,u):
    s.bg('fff6e7')
    s.cap('30 September 2026    /    StickerBook',105,133,BLUE)
    s.art(video('phop')(94.18+v*.56),0,196,1920,704,crop=(0,196,1920,704))
    s.text('A human teaches a path. The host checks each move.',960,1003,46,INK,'sans','c')
@shot(290.99,'Open source',.38)
def opensource(s,t,v,u):
    s.bg('fff5e1')
    s.text('Open source',952,445,189,INK,'ser','c')
    s.trace(301,515,1619,510,step(v,.04,1.39),BLUE,6)
    s.text('We’re helping build it.',960,734,111,RUST,'it','c',step(t,292.87,293.32))
    flight(s,t,119+u*1728,426-268*sin(pi*u),225)

def planets(s,t,v,scale=1):
    # The same arc carries a mark, a bird, and then an exchanged gift.
    pts=[(356+58*sin(v*.5),530+41*sin(v*.65)),(955+50*cos(v*.41),618+32*sin(v*.72)),(1551+44*sin(v*.39),462+43*cos(v*.63))]
    for j in range(3):
        x,y=pts[j]
        r=(229+12*sin(v*.61+j*1.4))*scale
        nxt=pts[(j+1)%3]
        if j!=2:
            z=step(v,1.15+j*.87,2.24+j*.87)
            if z:s.path([(lin(x,nxt[0],k/100),lin(y,nxt[1],k/100)-129*sin(k*pi/100)) for k in range(int(z*100)+1)],GOLD,3,.85)
        s.dot(x,y,r+9,WHITE,.47,2)
    for j,(x,y) in enumerate(pts):
        r=(229+12*sin(v*.61+j*1.4))*scale
        s.window(['page/farm','page/space','page/beach'][j],x,y,r,1.04,[.26,.42,.73][j])
        s.sprite(['frog','astronaut/wave','crab/claw-up'][j],x+11,y+r*.28+13*sin(v*2+j),r*.82,6*sin(v+j))
    return pts
@shot(294.56,'An invitation / 2027',.47)
def newyear(s,t,v,u):
    s.bg()
    s.text('2027',960,526,309,GOLD,'ser','c')
    s.text('What if our worlds could meet?',960,718,91,WHITE,'it','c',step(v,.31,.94))
    tracks(s,t,916,.7,.46,.75)
@shot(297.35,'Interoperable worlds / concept',.42)
def future(s,t,v,u):
    s.bg()
    s.cap('2027    /    A proposal',101,121,GOLD)
    a=step(t,304.63,305.29)
    s.text('Interoperable worlds',1833,139,86,WHITE,'it','r',1-a)
    s.text('A bazaar of possibilities',1833,139,86,WHITE,'it','r',a)
    pts=planets(s,t,v)
    for j in range(2):
        q=step(v,1+j*2.13,3.17+j*2.13)
        if q>0 and q<1:
            x=lin(pts[j][0],pts[j+1][0],q)
            y=lin(pts[j][1],pts[j+1][1],q)-214*sin(pi*q)
            flight(s,t,x,y-43,211,8*sin(pi*q*2))
    if v>5.34:
        for j in range(3):
            # The three gift paths cross the former borders.
            q=step(v,5.38+j*.69,9.25+j*1.18)
            x=lin(pts[j][0],pts[(j+1)%3][0],q)
            y=lin(pts[j][1],pts[(j+1)%3][1],q)+(332 if j==2 else -201)*sin(pi*q)-80
            sz=157*step(v,5.34+j*.69,5.74+j*.69)
            s.sprite(['flower','starfish','fish'][j],x,y,sz,14*sin(v*1.2+j))
    s.text('Each community would set its own rules.',960,972,64,WHITE,'ser','c',step(t,305.5,306.35))
@shot(310.95,'Capability and permission',.47)
def stop(s,t,v,u):
    s.bg()
    s.art('ch/brake-engine-path',0,0,820,1080,zoom=1.005+.023*u,fy=.09)
    s.cap('A question for 2027',980,174,GOLD,sz=26)
    for j,(at,txt) in enumerate([(311.37,'As agents learn'),(312.57,'to do more,'),(314.01,'who gets to say'),(315.31,'stop?')]):
        a=step(t,at,at+.56)
        s.text(txt,968,364+131*j+12*(1-a),115 if j!=3 else 153,WHITE if j!=3 else GOLD,'it' if j==3 else 'ser',a=a,mx=859)
@shot(318.18,'A place at the table',.54)
def place(s,t,v,u):
    s.bg('f8f1e2')
    s.cap('AlphaClaw    /    Contributor Wiki',110,145,BLUE,sz=27)
    s.text('“Add a short title and a few',106,386,106,INK)
    s.text('useful sentences.”',106,514,106,INK)
    s.trace(117,718,1688,718,step(t,319.15,321.46),BLUE,3)
    if t>321.41:
        s.line(129,607,129,697,RUST,5,.5+.5*cos(6*v))
        s.text('Who would you invite?',1788,883,76,RUST,'it','r',step(t,321.88,322.8))
    s.source('github.com/PaulTiffany/AlphaClaw/wiki/Contributing',108,997,BLUE)
@shot(324.82,'BGI Commons',.49)
def community(s,t,v,u):
    s.bg('f4efdf')
    s.card('commons',86,106-87*u,1748,1234,-1.28+.72*u,fit='in')
    s.rect(0,915,1920,165,DARK,.96)
    s.text('bgicommons.org',960,1025,68,WHITE,'sans','c')
@shot(330.27,'Together',.55)
def returnto(s,t,v,u):
    s.bg()
    tracks(s,t,664,.7,.5,.84)
    art=['term/04','ch/handholds','crab','page/school','page/space','page/beach']
    for i,img in enumerate(art):
        x=205+302*i
        r=(131+3*sin(v*1.27+i))*pop((v-i*.29)/.77)
        y=614+49*sin(i*1.35+v*.7)
        s.window(img,x,y,r,1.02,fy=.43)
        if i>=3:s.sprite(['frog','astronaut','crab'][i-3],x,y+21,r*.96)
    s.text('What can we build together?',960,264,109,WHITE,'ser','c')
    s.text('What can we help one another become?',960,915,82,GOLD,'it','c',step(t,333.45,334.22))
@shot(336.24,'Handholds',.51)
def returnhand(s,t,v,u):
    s.bg('fbf9f3')
    faceart(s,t)
    s.text('A good team',108,347,127,INK)
    s.text('leaves handholds',106,503,128,BLUE,'it')
    s.text('for other people.',108,646,118,INK)
    s.trace(115,714,1114,715,step(v,.5,2.02),BLUE,5)
    s.text('Come build with us.',117,874,86,RUST,'it',a=step(t,338.96,339.51))
@shot(340.22,'Six Miniatures / Invitation',.46)
def finale(s,t,v,u):
    s.bg()
    tracks(s,t,544,.72,.56,.87)
    sung(s,t,4,960,264,119,WHITE,GOLD)
    sung(s,t,5,960,891,139,WHITE,CY)
@shot(346.97,'Credits / BGI Commons',.47)
def credits(s,t,v,u):
    s.bg()
    s.cap('BGI Commons    /    Omega Builders    /    18 December 2026',960,126,CY,'c',25)
    s.text('The Handholds',960,316,155,WHITE,'ser','c')
    s.text('A film by Paul Carver Tiffany III',960,420,64,GOLD,'it','c')
    s.text('Narration performed using Paul Tiffany’s authorized synthetic voice.',960,577,51,WHITE,'sans','c')
    s.text('Written with ChatGPT     /     Music composed with Suno     /     Film assembly by Codex',960,668,40,WHITE,'sans','c')
    s.text('AlphaClaw film and diagrams by Derek Tiffany and Paul Carver Tiffany III',960,774,39,MUT,'sans','c')
    s.text('Adapted excerpts    /    creativecommons.org/licenses/by/4.0/',960,834,35,MUT,'sans','c')
    s.text('Come build with us.     bgicommons.org',960,991,70,GOLD,'it','c')
    s.rect(0,0,1920,1080,'060c13',.94*step(t,352.39,352.94))

