"""Decode the entire deliverable and sample selected frames for visual review."""
from sheets import *
import numpy as np,json
def review(path):
    v=cv2.VideoCapture(str(path),cv2.CAP_FFMPEG,[cv2.CAP_PROP_N_THREADS,4])
    fps=v.get(5)
    points=[[0,3.12,4.74,5.98,9.6,11,16.83,23.5,28.31,29.7,36.89,45,50.4,53.9,58.1,63.7,66.73,72,79.3,87.7,89.63,94.92,101.3,113.32],
            [118.1,119.85,122.87,125,128.5,134.42,138.43,142,146.58,148.9,154.51,155.93,160.49,166,168.22,171.4,175.3,181.35,185.64,190,200.91,205.96,208.67,215.34],
            [217,220.8,226.1,231.34,235.2,241.35,243.85,246.51,250.92,255.25,256.68,261.55,265.47,268.92,270.36,271.83,272.86,274.44,276.08,279.5,285.15,288.77,293.47,295.26],
            [297,299.5,300.7,302.2,304.42,309.8,315.19,318.9,323.32,326.57,332.43,335.58,339.65,341.03,343.66,346.84,347.47,350.3,352.31,352.76]]
    frames={int(t*fps):(j,t) for j,ts in enumerate(points) for t in ts}
    n=0;metrics=[];imgs=[[] for _ in points]
    prev=None
    while True:
        ok=v.grab()
        if not ok:break
        if n in frames or n%max(1,round(fps/10))==0:
            ok,a=v.retrieve();assert ok,n
            small=cv2.resize(a,(144,81),interpolation=cv2.INTER_LINEAR).astype('f')
            metrics.append([n/fps,float(small.mean()),float(small.std()),float(abs(prev-small).mean()) if prev is not None else 0])
            prev=small
            if n in frames:
                j,t=frames[n]
                imgs[j].append((Image.fromarray(cv2.cvtColor(cv2.resize(a,(480,270),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)),t))
        n+=1
    print('frames',n,'fps',fps,flush=True)
    for j,ss in enumerate(imgs):sheet(ss,'screen'+str(j),4,338,190)
    a=np.array(metrics)
    runs=[(r[0,0],r[-1,0]) for r in np.split(a,np.where(a[:,3]>.09)[0]) if len(r)>0 and r[-1,0]-r[0,0]>2.4]
    print('Low content',a[a[:,2]<6,:2][:15],'static spans',runs)
    Path('work/'+Path(path).stem+'-review.json').write_text(json.dumps(dict(frames=n,fps=fps,duration=n/fps,least_detail=a[a[:,2].argmin(),:].tolist(),static_spans=runs),indent=1))
if __name__=='__main__':review(sys.argv[1])

