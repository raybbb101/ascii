import json
face=open('face.txt').read(); full=open('full.txt').read()
sp=json.load(open('sprite.json'))
pal={};P=[]
def pi(h):
    if h not in pal: pal[h]=len(P);P.append(h)
    return chr(0x100+pal[h])
cf={}
for k,rows in sp['frames'].items():
    ch='';fg='';bg=''
    for row in rows:
        for c in row:
            if c is None: ch+=' ';fg+=chr(0x100);bg+=chr(0x100)
            else: ch+=c[0];fg+=pi(c[1]);bg+=pi(c[2])
    cf[k]=[ch,fg,bg]
sp={'w':sp['w'],'h':sp['h'],'pal':P,'cf':cf}
tpl=open('tpl.html').read()
out=tpl.replace('%%FULL%%',full).replace('%%FACE%%',face).replace('%%SPRITE%%',json.dumps(sp,ensure_ascii=False)).replace('%%BG%%',open('bg.json').read())
open('index.html','w').write(out); print(len(out))
