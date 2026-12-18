"""The Handholds | 1920x1080 design space, Skia CPU, no browser or network at render."""
import sys,math,random,os,json,re,base64,subprocess
from functools import lru_cache
from pathlib import Path
from math import pi,sin,cos,exp
sys.path.insert(0,str(Path('work/vendor').resolve()))
import skia as sk, numpy as np, cv2
from PIL import Image
cv2.setNumThreads(1)
S=Path('sources')
projects=S/'projects' if (S/'checksums.json').exists() else Path('..')
ST=projects/'stickerbook'
CH=projects/'chalked'
AL=projects/'AlphaClaw/assets/chad'
M={'chalk':CH/'video/chalked_tour.mp4','bell':projects/'come-to-AGI-26/BGI-Open-Build/media/bellman-shadow-pricing.mp4','alpha':S/'alpha-film.mp4','phop':ST/'video/output/stickerbook-phop.mp4','board':S/'board.mp4','game':S/'game.mp4'}
USED=set()
def get(name):return json.loads(Path('work/'+name+'.json').read_text('utf8'))
words=get('words')
cues=get('cues')
def clamp(x):return min(1,max(0,x))
def ease(x):
    x=clamp(x);return x*x*(3-2*x)
def step(t,a,b):return ease((t-a)/(b-a))
def pop(u):
    u=clamp(u)
    return 1+(u-1)**2*(2.42*(u-1)+1.42)
def lin(a,b,u):return a+(b-a)*u
def rgb(col):return int('ff'+col,16)
def P(col,a=1,w=0):
    p=sk.Paint(Color=rgb(col),AntiAlias=True)
    if w:p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(sk.Paint.kRound_Cap);p.setStrokeJoin(sk.Paint.kRound_Join)
    p.setAlphaf(clamp(a))
    return p
R=sk.Rect.MakeXYWH
linear=sk.SamplingOptions(sk.FilterMode.kLinear)
DARK='101e29'; INK='172b39'; WHITE='fffaf0'; BONE='f5efdf'; BLUE='217791'; CY='6de2df'; GOLD='ffc467'; RED='ee805d'; RUST='b7482d'; MUT='abc2cd'; LIL='b5a1ee'
FACES={'ser':'BASKVILL.TTF','it':'GARAIT.TTF','gar':'GARA.TTF','bold':'GARABD.TTF','sans':'GIL_____.TTF','sb':'GILB____.TTF','mono':'consola.ttf','heavy':'GILSANUB.TTF','pop':'GILLUBCD.TTF'}
@lru_cache(None)
def face(key):
    path=Path('C:/Windows/Fonts')/FACES[key]
    f=sk.Typeface.MakeFromFile(str(path));assert f,key
    return f
@lru_cache(320)
def font(key,size):
    f=sk.Font(face(key),size)
    f.setSubpixel(True);f.setHinting(sk.FontHinting.kNone);f.setEdging(sk.Font.Edging.kAntiAlias)
    return f
def measure(text,size,key='ser',track=0):
    f=font(key,size)
    return sum(f.measureText(c) for c in text)+track*(len(text)-1) if track else f.measureText(text)
@lru_cache(86)
def im(name):
    if name.startswith('ch/'):p=next(AL.glob(name[3:]+'.*'))
    elif name.startswith('term/'):p=next((CH/'surface/eula/art').glob(name[5:]+'*'))
    elif name.startswith('page/'):p=ST/'web/static/assets/pages'/(name[5:]+'.svg')
    elif name.startswith('s/'):
        a=name[2:].split('/')
        p=ST/'assets/_generated_sprite_refresh/cropped'/a[0]/((a[1] if len(a)>1 else 'rest')+'.png')
    elif name=='crab':p=S/'alpha/assets/brand/alphaclaw-logo.png'
    elif name.startswith('shot/'):p=CH/'video/shots'/(name[5:]+'.png')
    else:p=S/(name+'.png')
    USED.add(str(p))
    if p.suffix=='.svg':
        encoded=re.search(r'base64,([^"]+)',p.read_text('utf8'))
        if encoded:
            raw=base64.b64decode(encoded[1])
            pic=sk.Image.MakeFromEncoded(sk.Data.MakeWithCopy(raw))
        else:
            svg=sk.SVGDOM.MakeFromStream(sk.MemoryStream(p.read_bytes()))
            surf=sk.Surface(1916,717)
            svg.setContainerSize(sk.Size(1916,717))
            svg.render(surf.getCanvas())
            pic=surf.makeImageSnapshot()
    else:pic=sk.Image.open(str(p))
    assert pic,name
    return pic.makeRasterImage()
@lru_cache(10)
def video(name):
    USED.add(str(M[name]))
    class Clip:
        def __init__(self):
            self.v=cv2.VideoCapture(str(M[name]),cv2.CAP_FFMPEG,[cv2.CAP_PROP_N_THREADS,3])
            assert self.v.isOpened(),name
            self.n=-1;self.fps=self.v.get(5);self.length=int(self.v.get(7))
        def __call__(self,t):
            n=max(0,min(self.length-1,round(t*self.fps)))
            if n!=self.n:
                if n<self.n or n-self.n>18:
                    self.v.set(cv2.CAP_PROP_POS_FRAMES,n)
                else:
                    for _ in range(self.n+1,n):self.v.grab()
                ok,arr=self.v.read();assert ok,(name,t)
                self.buf=cv2.cvtColor(arr,cv2.COLOR_BGR2BGRA)
                self.pic=sk.Image.fromarray(self.buf, colorType=sk.kBGRA_8888_ColorType,alphaType=sk.kOpaque_AlphaType,copy=False)
                self.n=n
            return self.pic
    return Clip()
@lru_cache(7)
def paper(col):
    rng=np.random.default_rng(41)
    base=np.array(list(bytes.fromhex(col)),dtype=np.float32)
    y,x=np.ogrid[:1080,:1920]
    tone=3.6-4.3*((x-770)**2/920**2+(y-440)**2/620**2)
    tone+=rng.normal(size=(1080,1920))*2.6
    tone+=cv2.resize(rng.normal(size=(38,65)).astype('f'),(1920,1080),interpolation=cv2.INTER_LINEAR)*1.4
    plane=np.zeros((1080,1920,4),np.uint8)
    plane[:,:,:3]=np.clip(base[::-1]+tone[:,:,None],0,255).astype('uint8')
    plane[:,:,3]=255
    return sk.Image.fromarray(plane,colorType=sk.kBGRA_8888_ColorType,alphaType=sk.kOpaque_AlphaType)
class Stage:
    def __init__(self,w,h):
        self.buf=np.empty((h,w,4),'uint8')
        self.surf=sk.Surface.MakeRasterDirect(sk.ImageInfo.MakeN32Premul(w,h),self.buf)
        self.c=self.surf.getCanvas();self.c.scale(w/1920,h/1080)
    def bg(self,col=DARK):self.c.drawImage(paper(col),0,0,linear)
    def rect(self,x,y,w,h,col,a=1,r=0,stroke=0):
        if w>0 and h>0 and a>0:self.c.drawRoundRect(R(x,y,w,h),r,r,P(col,a,stroke))
    def dot(self,x,y,r,col,a=1,w=0):
        if a>0 and r>0:self.c.drawCircle(x,y,r,P(col,a,w))
    def line(self,x,y,xx,yy,col,w=2,a=1):
        if a>0:self.c.drawLine(x,y,xx,yy,P(col,a,w))
    def path(self,pts,col,w=3,a=1,closed=False):
        if len(pts)<2 or a<=0:return
        p=sk.Path();p.addPoly(pts,closed)
        self.c.drawPath(p,P(col,a,w))
    def text(self,s,x,y,sz=60,col=WHITE,k='ser',align='l',a=1,track=0,mx=1900):
        if a<=0:return
        width=measure(s,sz,k,track)
        if width>mx:
            sz=round(sz*mx/width,1);width=measure(s,sz,k,track)
        x-={'l':0,'c':width/2,'r':width}[align]
        f=font(k,sz);paint=P(col,a)
        if track:
            for letter in s:
                self.c.drawString(letter,x,y,f,paint);x+=f.measureText(letter)+track
        else:self.c.drawString(s,x,y,f,paint)
    def cap(self,s,x,y,col=CY,align='l',sz=30,a=1,tracking=4):
        self.text(s.upper(),x,y,sz,col,'sb',align,a,tracking)
    def art(self,src,x=0,y=0,w=1920,h=1080,fit='cover',zoom=1,fx=.5,fy=.5,a=1,rad=0,tilt=0,crop=None):
        if a<=0 or w<1 or h<1:return
        if type(src)==str:src=im(src)
        left,top,W,H=crop or (0,0,src.width(),src.height())
        sc=(min if fit=='in' else max)(w/W,h/H)*zoom
        dw,dh=W*sc,H*sc
        self.c.save()
        if tilt:self.c.rotate(tilt,x+w/2,y+h/2)
        if rad:self.c.clipRRect(sk.RRect.MakeRectXY(R(x,y,w,h),rad,rad),True)
        else:self.c.clipRect(R(x,y,w,h))
        paint=sk.Paint(Alphaf=clamp(a)) if a<1 else None
        self.c.drawImageRect(src,R(left,top,W,H),R(x+(w-dw)*fx,y+(h-dh)*fy,dw,dh),linear,paint)
        self.c.restore()
    def sprite(self,name,x,y,size,tilt=0,a=1):
        self.art('s/'+name,x-size/2,y-size/2,size,size,'in',a=a,tilt=tilt)
    def window(self,src,x,y,r,zoom=1,fx=.5,fy=.5,a=1):
        if r<1:return
        self.c.save();self.c.clipPath(sk.Path.Circle(x,y,r),True)
        self.art(src,x-r,y-r,r*2,r*2,zoom=zoom,fx=fx,fy=fy,a=a);self.c.restore()
    def shadow(self,x,y,w,h,angle=0):
        self.c.save();self.c.rotate(angle,x+w/2,y+h/2)
        p=P('07141d',.24);p.setMaskFilter(sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,17))
        self.c.drawRect(R(x+6,y+19,w,h),p);self.c.restore()
    def card(self,src,x,y,w,h,angle=0,**kwargs):
        self.shadow(x,y,w,h,angle)
        self.c.save();self.c.rotate(angle,x+w/2,y+h/2)
        self.rect(x-10,y-10,w+20,h+20,'ffffff')
        self.art(src,x,y,w,h,**kwargs);self.c.restore()
    def trace(self,x,y,xx,yy,u,col=CY,width=4,rough=1):
        u=clamp(u)
        if u<=0:return
        n=int(abs(xx-x)/7)+8
        pts=[(lin(x,xx,j/n),lin(y,yy,j/n)+rough*(sin(j*.28)+.85*sin(j*2.3))) for j in range(int(n*u)+1)]
        self.path(pts,col,width,.92)
        self.path([(x+1,y+2*sin(i*.28)) for i,(x,y) in enumerate(pts)],col,width+1,.22)
    def source(self,s,x=94,y=1004,col=MUT):
        self.text(s,x,y,29,col,'mono',mx=1720)

