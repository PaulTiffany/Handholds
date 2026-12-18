from film import *
from sheets import sheet
import sys
class Frame(Stage):
    def text(self,s,x,y,sz=60,col=WHITE,k='ser',align='l',a=1,track=0,mx=1900):
        w=min(mx,measure(s,sz,k,track))
        x0=x-{'c':w/2,'l':0,'r':w}[align]
        if a>.1 and (x0<65 or x0+w>1858 or y>1035 or y<49):print('edge',s,round(x0),round(x0+w),round(y))
        super().text(s,x,y,sz,col,k,align,a,track,mx)
if __name__=='__main__':
    st=Frame(864,486)
    shots.sort()
    thumbs=[]
    for t in map(float,sys.argv[1:]):
        i=bisect.bisect_right([s[0] for s in shots],t)-1
        start,_,_,fn=shots[i]
        fn(st,t,t-start,(t-start)/((shots[i+1][0] if i+1<len(shots) else cues['end'])-start))
        thumbs.append((Image.fromarray(cv2.cvtColor(st.buf,cv2.COLOR_BGRA2RGB)),t))
    sheet(thumbs,'fixes',3,423,238)

