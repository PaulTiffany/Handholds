from pathlib import Path
from PIL import Image,ImageDraw,ImageOps,ImageFont
import cv2,sys,math
F=ImageFont.truetype('consola.ttf',14)
M={'chalk':'../chalked/video/chalked_tour.mp4','bell':'../come-to-AGI-26/BGI-Open-Build/media/bellman-shadow-pricing.mp4','alpha':'sources/alpha-film.mp4','play':'../stickerbook/video/output/stickerbook-phop.mp4'}
def sheet(ims,path,n=4,w=292,h=165):
    base=Image.new('RGB',(w*n,(h+22)*math.ceil(len(ims)/n)),'#13202d')
    d=ImageDraw.Draw(base)
    for i,(im,lab) in enumerate(ims):
        if isinstance(im,Path): im=Image.open(im)
        im=ImageOps.contain(im,(w-2,h))
        x=i%n*w;y=i//n*(h+22)
        base.paste(im,(x+(w-im.width)//2,y))
        d.text((x+6,y+h+2),str(lab),fill='white',font=F)
    base.save('work/'+path+'.jpg',quality=88)
def vid(f,ts):
    v=cv2.VideoCapture(str(f));items=[]
    for s in ts:
        v.set(cv2.CAP_PROP_POS_MSEC,s*1000)
        ok,a=v.read()
        if ok:items.append((Image.fromarray(cv2.cvtColor(cv2.resize(a,(576,324),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)),s))
    v.release()
    return items
if __name__=='__main__':
    if len(sys.argv)>1:sheet(vid(sys.argv[1],map(float,sys.argv[2:])),'check')
    else:
        for nm,globs in [('chad',['../AlphaClaw/assets/chad/*']),('terms',['../chalked/surface/eula/art/*','../chalked/surface/assets/*','../chalked/video/shots/*','sources/alpha/assets/brand/*'])]:
            sheet([(p,p.stem) for g in globs for p in sorted(Path(g).parent.glob('*')) if p.suffix.lower() in ('.png','.jpg','.webp')],nm,5,232,139)
        for k,f in M.items():
            sheet(vid(f,range(2,dict(chalk=180,bell=90,alpha=162,play=180)[k],4 if k=='bell' else 7)),k)

