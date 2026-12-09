import json
face=open('face.txt').read(); full=open('full.txt').read()
sp=json.load(open('sprite.json'))
tpl=open('tpl.html').read()
out=tpl.replace('%%FULL%%',full).replace('%%FACE%%',face).replace('%%SPRITE%%',json.dumps(sp,ensure_ascii=False)).replace('%%BG%%',open('bg.json').read())
open('index.html','w').write(out); print(len(out))
