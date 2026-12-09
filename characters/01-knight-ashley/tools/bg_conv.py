import numpy as np, json
from PIL import Image, ImageFilter
COLS,ROWS=300,82
im=Image.open('corridor.png').convert('RGB')
im=im.resize((COLS,ROWS),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2,percent=80,threshold=1))
a=np.asarray(im).astype(float)/255
lum=0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2]
lo,hi=np.percentile(lum,1),np.percentile(lum,99.6)
L=np.clip((lum-lo)/(hi-lo),0,1)
ramp=" .`':,;-~_^\"!il|/\\()1tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
Ld=0.12+0.88*L**0.95
rng=np.random.default_rng(5)
chars=''.join(ramp[max(1,min(len(ramp)-1,int(np.clip(Ld[y,x]+(rng.random()-.5)*.04,0,1)*(len(ramp)-1)+.5)))] for y in range(ROWS) for x in range(COLS))
col=np.clip(a/ max(np.percentile(a.max(-1),99.5),1e-3),0,1)
col=np.clip(0.05+1.08*col,0,1)
# palette quantize
q=Image.fromarray((col*255).astype(np.uint8)).quantize(colors=200,method=Image.MEDIANCUT)
pal=q.getpalette()[:600]
idx=np.asarray(q)
palhex=['#%02x%02x%02x'%tuple(pal[i*3:i*3+3]) for i in range(200)]
# torch mask: bright warm
hot=((a[...,0]>0.55)&(a[...,0]>a[...,2]*1.4)&(lum>0.45)).astype(int)
idxs=''.join(chr(48+int(v)) for v in idx.ravel())  # 48..247
json.dump({'cols':COLS,'rows':ROWS,'chars':chars,'pal':palhex,'idx':idxs,'hot':''.join(map(str,hot.ravel()))},open('bg.json','w'),ensure_ascii=False)
# floor line estimate: row where luminance pattern changes
print(np.round(lum.mean(1)[::4],2))
