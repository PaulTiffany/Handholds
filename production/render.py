from film import *
import argparse,time
from sheets import sheet
def render(w,fps,out,start,end,still=False):
    h=w*9//16
    layers=[Stage(w,h),Stage(w,h)]
    shots.sort()
    cuts=[q[0] for q in shots]+[cues['end']]
    def draw(t):
        idx=bisect.bisect_right(cuts,t)-1
        def paint(i,v,slot):
            t0=cuts[i]
            c=layers[slot]
            before=c.c.getSaveCount()
            shots[i][3](c,v,v-t0,clamp((v-t0)/(cuts[i+1]-t0)))
            assert c.c.getSaveCount()==before
            return c.buf
        fade=shots[idx][2]
        pix=paint(idx,t,0)
        if idx and fade and t<cuts[idx]+fade:
            prev=paint(idx-1,cuts[idx]-.001,1)
            a=step(t,cuts[idx],cuts[idx]+fade)
            cv2.addWeighted(prev,1-a,pix,a,0,pix)
        return pix
    begin=time.perf_counter()
    if still:
        samples=[]
        for a,b in zip(cuts,cuts[1:]):
            if a>=start and a<end:
                t=a+(b-a)*.66
                arr=draw(t)
                samples.append((Image.fromarray(cv2.cvtColor(arr,cv2.COLOR_BGRA2RGB)),round(t,2)))
        sheet(samples,out,3,428,241)
        return
    # Stream frames to encoder. No intermediate image sequence.
    codec=['-c:v','h264_nvenc','-preset','p6','-rc','vbr','-cq','16','-b:v','0','-maxrate','30M','-bufsize','48M','-spatial-aq','1','-aq-strength','7','-g','60'] if fps==30 and not args.cpu else ['-c:v','libx264','-preset','veryfast','-crf','18','-threads','5']
    cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{w}x{h}','-framerate',str(fps),'-i','-','-ss',str(start),'-i','delivery/The Handholds.wav','-map','0:v:0','-map','1:a:0','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',*codec,'-c:a','aac','-b:a','320k','-t',str(end-start),'-movflags','+faststart',out]
    if args.video_only:
        cmd=cmd[:cmd.index('-ss')]+['-an']+cmd[cmd.index('-vf'):cmd.index('-c:a')]+['-movflags','+faststart',out]
    enc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    try:
        for i in range(round((end-start)*fps)):
            t=start+i/fps
            buf=draw(t)
            enc.stdin.write(buf)
            if i%(fps*10)==0:print(round(t,1),round(i/max(.01,time.perf_counter()-begin),1),'fps',flush=True)
    finally:
        enc.stdin.close()
    assert enc.wait()==0
    Path('work/'+Path(out).stem+'-files.json').write_text(json.dumps(sorted(USED),indent=1))
    if start==0:Path('work/shots.json').write_text(json.dumps([dict(start=a,name=b,dissolve=f) for a,b,f,_ in shots],indent=1))
    print('seconds',round(time.perf_counter()-begin,2))
if __name__=='__main__':
    q=argparse.ArgumentParser()
    q.add_argument('--out',default='work/preview.mp4')
    q.add_argument('--start',type=float,default=0)
    q.add_argument('--end',type=float,default=round(cues['end']*30)/30)
    q.add_argument('--stills',action='store_true')
    q.add_argument('--cpu',action='store_true')
    q.add_argument('--video-only',action='store_true')
    q.add_argument('--final',action='store_true')
    args=q.parse_args()
    render(1920 if args.final else 864,30 if args.final else 12,args.out,args.start,args.end,args.stills)

