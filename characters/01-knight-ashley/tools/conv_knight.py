import sys, numpy as np, html, json
from PIL import Image, ImageFilter, ImageDraw, ImageFont
src,W,H,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
im=Image.open(src).convert('RGBA').resize((W,H),Image.LANCZOS)
rgb=im.convert('RGB').filter(ImageFilter.UnsharpMask(radius=max(2,W/40),percent=70,threshold=1)).filter(ImageFilter.UnsharpMask(radius=1.0,percent=100,threshold=1))
a=np.asarray(rgb).astype(float)/255
A=np.asarray(im)[...,3].astype(float)/255
A=np.asarray(Image.fromarray((A*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(float)/255
lum=0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2]
m=A>0.5
lo,hi=np.percentile(lum[m],2),np.percentile(lum[m],99.5)
L=np.clip((lum-lo)/(hi-lo),0,1)
gain=0.97/max(hi,1e-3)
hsv=np.asarray(Image.fromarray(np.clip(a*gain*255,0,255).astype(np.uint8)).convert('HSV')).astype(float)/255
hsv[...,1]=np.clip(hsv[...,1]*1.15,0,1)
hsv[...,2]=np.clip(0.24+0.86*hsv[...,2]**0.85,0,1)
col=np.asarray(Image.fromarray((hsv*255).astype(np.uint8),'HSV').convert('RGB')).astype(float)
ramp=" .`':,;-~_^\"!il|/\\()1tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
dense=ramp[12:]
rng=np.random.default_rng(7)
# background: royal night with faint gold radial glow + fbm noise
yy,xx=np.mgrid[0:H,0:W]/np.array([H,W])[:,None,None]
def noise(s,seed):
    r=np.random.default_rng(seed).random((max(2,int(H/s)),max(2,int(W/s))))
    return np.asarray(Image.fromarray((r*255).astype(np.uint8)).resize((W,H),Image.BICUBIC)).astype(float)/255
n=0.5*noise(10,1)+0.3*noise(5,2)+0.2*noise(2.5,3)
g=np.exp(-(((xx-0.5)/0.35)**2+((yy-0.42)/0.45)**2))
bl=np.clip(0.05+0.22*n+0.22*g,0,1)
bgc=np.stack([20+60*g+25*n,24+48*g+25*n,48+30*g+50*n],-1)
# rays of light
ang=np.arctan2(yy-0.0,xx-0.5); ray=(np.sin(ang*14)*0.5+0.5)**6*np.clip(1-yy,0,1)
bl=bl+0.12*ray; bgc=bgc+np.stack([90,75,30],-1)*ray[...,None]
# subject density floor
Ls=0.18+0.82*L**1.15
LL=Ls*A+bl*(1-A)
C=col*A[...,None]+bgc*(1-A[...,None])
# rim glow at edge of subject
edge=np.clip(A*(1-A)*4,0,1); C=C+np.stack([60,55,30],-1)*edge[...,None]
C=np.clip(C,0,255).astype(int)//4*4
chars=[]
for y in range(H):
    row=[]
    for x in range(W):
        v=np.clip(LL[y,x]+(rng.random()-0.5)*0.05,0,1)
        if A[y,x]>0.5: row.append(dense[min(len(dense)-1,int(v*(len(dense)-1)+0.5))])
        else: row.append(ramp[max(1,min(len(ramp)-1,int(v*(len(ramp)-1)+0.5)))])
    chars.append(row)
lines=[]
for y in range(H):
    s=[];x=0
    while x<W:
        c=tuple(C[y,x]); j=x
        while j<W and tuple(C[y,j])==c: j+=1
        s.append('<i style="color:#%02x%02x%02x">%s</i>'%(c+(html.escape(''.join(chars[y][x:j])),))); x=j
    lines.append(''.join(s))
open(out+'.txt','w').write('\n'.join(lines))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',12)
pv=Image.new('RGB',(W*7,H*13),(6,6,12)); d=ImageDraw.Draw(pv)
for y in range(H):
    for x in range(W): d.text((x*7,y*13),chars[y][x],fill=tuple(int(v) for v in C[y,x]),font=f)
pv.save(out+'_pv.png')
pv.resize((pv.width//2,pv.height//2),Image.LANCZOS).save(out+'_pvs.png')
