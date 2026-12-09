import numpy as np, json, colorsys, sys
from PIL import Image, ImageFilter, ImageDraw, ImageFont
SX=float(sys.argv[1]) if len(sys.argv)>1 else 1.6
def load(f):
    im=Image.open(f).convert('RGBA');a=np.asarray(im).astype(float)
    A=(a[...,3]>140).astype(np.uint8)*255
    return a,np.asarray(Image.fromarray(A).filter(ImageFilter.MinFilter(3))).astype(float)/255
S1=load('sheet.png');S2=load('walk.png')
JOBS=[('idle',S1,(1,39)),('atk',S1,(137,199)),('walkA',S2,(0,42)),('walkB',S2,(42,90)),('walkC',S2,(90,141)),('walkD',S2,(141,199))]
names=[j[0] for j in JOBS]
y0,y1=16,94;BW=66
dense="tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
out={}
for n,(a,A),(s,e) in JOBS:
    m=A[y0+4:y0+30,s:e]; cx=s+(m.sum(0)*np.arange(e-s)).sum()/max(m.sum(),1)
    x0=int(round(cx-BW/2))
    rgba=np.zeros((y1-y0,BW,4))
    for c in range(BW):
        px=x0+c
        if s<=px<e: rgba[:,c,:3]=a[y0:y1,px,:3]; rgba[:,c,3]=A[y0:y1,px]*255
    # premultiplied resize
    pm=rgba.copy(); pm[...,:3]*=pm[...,3:]/255
    W=int(BW*SX); H=int((y1-y0)*SX*0.55)
    def rs(arr): return np.asarray(Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).resize((W,H),Image.LANCZOS)).astype(float)
    P=np.stack([rs(pm[...,i]) for i in range(4)],-1)
    al=P[...,3]/255; col=P[...,:3]/np.maximum(P[...,3:],1)
    col=np.clip(col,0,1)
    rows=[]
    for y in range(H):
        row=[]
        for x in range(W):
            if al[y,x]<0.5: row.append(None);continue
            c0=col[y,x]; l=0.2126*c0[0]+0.7152*c0[1]+0.0722*c0[2]
            g=c0.mean(); c1=g+(c0-g)*0.95
            fg=np.clip(c1*1.18+0.06,0,1); bg=np.clip(c1*0.62,0,1)
            ch=dense[min(len(dense)-1,int(np.clip((l-0.05)/0.85,0,1)*(len(dense)-1)))]
            hx=lambda c:'#%02x%02x%02x'%tuple(int(min(255,max(0,v*255)))//4*4 for v in c)
            row.append([ch,hx(fg),hx(bg)])
        rows.append(row)
    out[n]=rows
W=len(out['idle'][0]);H=len(out['idle'])
allc=[i for i in range(W) if any(out[n][r][i] for n in out for r in range(H))]
allr=[r for r in range(H) if any(out[n][r][i] for n in out for i in range(W))]
c0,c1=min(allc),max(allc)+1;r0,r1=min(allr),max(allr)+1
for n in out: out[n]=[row[c0:c1] for row in out[n][r0:r1]]
W=c1-c0;H=r1-r0;print(W,H)
json.dump({'w':W,'h':H,'frames':out},open('mini.json','w'),separators=(',',':'))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',11)
cw,chh=7,13
img=Image.new('RGB',((W*cw+20)*len(names),H*chh),(8,10,20));d=ImageDraw.Draw(img)
for k,n in enumerate(names):
    for y,row in enumerate(out[n]):
        for x,cell in enumerate(row):
            if not cell: continue
            X=k*(W*cw+20)+x*cw;Y=y*chh
            d.rectangle([X,Y,X+cw-1,Y+chh-1],fill=cell[2]); d.text((X,Y),cell[0],fill=cell[1],font=f)
img.save('pv2.png'); img.resize((img.width//2,img.height//2),Image.LANCZOS).save('pv2s.png')
