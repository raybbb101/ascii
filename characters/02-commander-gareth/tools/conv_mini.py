import numpy as np, json, colorsys, sys
from PIL import Image, ImageFilter, ImageDraw, ImageFont
def load(f):
    im=Image.open(f).convert('RGBA');a=np.asarray(im).astype(float)
    al=a[...,3]; rgb=a[...,:3]/255
    mx=rgb.max(-1); mn=rgb.min(-1); sat=(mx-mn)/np.maximum(mx,1e-3)
    halo=(mx>0.88)&(sat<0.10)            # white fringe left by background removal
    A=(al>110)&~(halo&(al<250))
    # only erode where the edge is halo-ish; keep skin/hair edges intact
    er=np.asarray(Image.fromarray(A.astype(np.uint8)*255).filter(ImageFilter.MinFilter(3)))>0
    edge=A&~er
    A=np.where(edge&((mx>0.85)&(sat<0.14)),False,A)
    A=np.asarray(Image.fromarray(A.astype(np.uint8)*255).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)))>0
    return a,A.astype(float)
S1=load('sheet.png');S2=load('walk.png');S3=load('combo.png')
def seg(x0,x1,extra=None,minus=None):
    def f(h,w):
        yy,xx=np.mgrid[0:h,0:w];m=(xx>=x0)&(xx<x1)
        if extra: m|=extra(yy,xx)
        if minus: m&=~minus(yy,xx)
        return m
    return f
f2x=lambda yy,xx:(xx>=98)&(xx<116)&(yy<42)
JOBS=[('idle',S1,seg(2,75),0),('atk',S1,seg(75,199),0),
 ('walkA',S2,seg(0,49),-1),('walkB',S2,seg(49,97),1),('walkC',S2,seg(97,146),1),('walkD',S2,seg(146,199),-1),
 ('c2',S3,seg(52,98,extra=f2x),0),('c4',S3,seg(138,199),0)]
names=[j[0] for j in JOBS]
# window in idle-sheet coords, sized like Ashley's (figure ~73% of window height)
_a,_A=S1; _m=JOBS[0][2](*_A.shape); _r=np.where((_A*_m).any(1))[0]
FT,FB=_r[0],_r[-1]; FH=FB-FT
y0=FT-0.24*FH; y1=FB+0.04*FH; BW=1.45*FH*1.0
SX=97/((y1-y0)*0.55)
dense="tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
out={}
for n,(a,A),mk,far in JOBS:
    a=a.copy(); M=mk(*A.shape); A=A*M
    xs=np.where(M.any(0))[0]; s,e=xs[0],xs[-1]+1
    rows_=np.where(A[:,s:e].any(1))[0]; bj=rows_[-1]
    rr,gg,bb=a[...,0]/255,a[...,1]/255,a[...,2]/255
    hair=(A>0)&(rr>0.7)&(gg>0.6)&(bb<0.8)&(rr-bb>0.1)
    hr=np.where(hair.sum(1)>=3)[0]; tj=hr[0]
    hm=hair[tj:tj+18,s:e]; cx=s+(hm.sum(0)*np.arange(e-s)).sum()/max(hm.sum(),1)
    if n=='idle': REF=(tj,bj)
    k=(REF[1]-REF[0])/(bj-tj)
    win_h=(y1-y0)/k; wy1=bj+(y1-REF[1])/k; wy0=wy1-win_h; win_w=BW/k
    x0=int(round(cx-BW/2))
    if far:
        LY=int(bj-(bj-tj)*0.24)
        th=A[LY:LY+4,s:e]; hip=s+(th.sum(0)*np.arange(e-s)).sum()/max(th.sum(),1)
        for yy in range(LY,bj+1):
            for xx in range(s,e):
                r,g,b=a[yy,xx,:3]/255
                if b>r*1.25: continue   # cape
                side=1 if xx>hip else -1
                ramp=min(1,(yy-LY)/4)
                if side==far: a[yy,xx,:3]=a[yy,xx,:3]*(1-0.2*ramp)*np.array([0.96,0.98,1.04])
                else: a[yy,xx,:3]=np.minimum(255,a[yy,xx,:3]*(1+0.06*ramp))
    sh=np.asarray(Image.fromarray(a[...,:3].astype(np.uint8)).filter(ImageFilter.UnsharpMask(radius=1,percent=90,threshold=1))).astype(float)
    full=np.zeros_like(a); 
    full[:,s:e,:3]=sh[:,s:e]; full[:,s:e,3]=A[:,s:e]*255
    full[...,:3]*=full[...,3:]/255
    W=int(BW*SX); H=int((y1-y0)*SX*0.55)
    PADN=60; full=np.pad(full,((PADN,PADN),(PADN,PADN),(0,0)))
    box=(cx-win_w/2+PADN,wy0+PADN,cx+win_w/2+PADN,wy1+PADN)
    def rs(arr): return np.asarray(Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).resize((W,H),Image.LANCZOS,box=box)).astype(float)
    P=np.stack([rs(full[...,i]) for i in range(4)],-1)
    al=P[...,3]/255; col=P[...,:3]/np.maximum(P[...,3:],1)
    col=np.clip(col,0,1)
    # smooth skin in the head area so the chin/jaw has no dark specks
    med=np.asarray(Image.fromarray((col*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(3))).astype(float)/255
    r_,g_,b_=col[...,0],col[...,1],col[...,2]
    sk=(r_>0.55)&(r_>g_)&(g_>b_)&((r_-b_)>0.1)
    skm=np.asarray(Image.fromarray(sk.astype(np.uint8)*255).filter(ImageFilter.MaxFilter(3)))>0
    head=np.zeros_like(sk); head[:int(H*0.6)]=True
    use=skm&head&(med.sum(-1)>col.sum(-1))
    col=np.where(use[...,None],med,col)
    # fill pin-holes in the head silhouette
    alc=np.asarray(Image.fromarray((al>0.5).astype(np.uint8)*255).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)))>0
    al=np.where(head&alc,1.0,al)
    rows=[]
    for y in range(H):
        row=[]
        for x in range(W):
            if al[y,x]<0.5: row.append(None);continue
            c0=col[y,x]; l=0.2126*c0[0]+0.7152*c0[1]+0.0722*c0[2]
            g=c0.mean(); c1=g+(c0-g)*0.95
            skin=(c0[0]>0.62 and c0[0]>c0[1]>c0[2] and c0[0]-c0[2]>0.12 and c0[0]-c0[2]<0.42)
            if skin: fg=np.clip(c1*1.06+0.03,0,1); bg=np.clip(c1*0.9,0,1)
            else: fg=np.clip(c1*1.12+0.05,0,1); bg=np.clip(c1*0.74,0,1)
            ch=dense[min(len(dense)-1,int(np.clip((l-0.05)/0.85,0,1)*(len(dense)-1)))]
            hx=lambda c:'#%02x%02x%02x'%tuple(int(min(255,max(0,v*255)))//4*4 for v in c)
            row.append([ch,hx(fg),hx(bg)])
        rows.append(row)
    for _ in range(2):
        for y in range(H):
            for x in range(W):
                if rows[y][x] is None: continue
                nb=sum(1 for dy in (-1,0,1) for dx in (-1,0,1) if (dy or dx) and 0<=y+dy<H and 0<=x+dx<W and rows[y+dy][x+dx] is not None)
                if nb<=2: rows[y][x]=None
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
