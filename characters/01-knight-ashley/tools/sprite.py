import json,sys
# palette: key -> (fg, bg)  bg None = transparent
P={
'h':('#ffe9a0','#c99a3a'),  # blond hair
'H':('#d9b25a','#8a6420'),  # hair shadow
's':('#ffe2c8','#e0a98a'),  # skin
'S':('#e0a98a','#b07a62'),  # skin shade
'e':('#1b3a7a','#f4efe6'),  # eye (blue on white)
'm':('#9a4a3a','#e0a98a'),  # mouth
'a':('#ffffff','#a9b4c4'),  # silver armor
'A':('#c8d2e0','#5d6878'),  # armor shadow
'w':('#ffffff','#e8e4d8'),  # white tabard
'g':('#fff2a0','#d4a020'),  # gold
'c':('#7fa0ff','#1e3a9a'),  # cape blue
'C':('#5a78d8','#122460'),  # cape dark
'b':('#ffffff','#c8e6ff'),  # blade
'k':('#e0b070','#6a4020'),  # leather / hilt
'd':('#8a94a8','#262c38'),  # boots dark
'x':('#ffffff',None),       # slash fx white
'y':('#ffe680',None),       # slash fx gold
'z':('#9fd0ff',None),       # slash fx blue
'.':(None,None),
}
F={}

F['idle1']=[
("      _vVv_       ","      hhhhh       "),
("     /VVVVV\      ","     hhhhhhh      "),
("    (V\o_o/V)     ","    hhHeseHhh     "),
("     |  ,  |      ","     HssSssH      "),
("      \ - /       ","      SsmsS       "),
("   _.=[#@#]=._    ","   cCaaagaaaCc    "),
("  /c(O|#W#|O)c\   ","  ccaAawgwaAacc   "),
(" /cc |[#|#]| cC\  "," cccAawwkwwaAcCc  "),
(" |cc ||_@_|| cC|  "," cccaAkkgkkAacCc  "),
(" |cC |#|H|#| Cc|  "," cCC.AwwbwwA.CCc  "),
(" |cC |#|H|#| Cc|  "," cCC.AwwbwwA.CCc  "),
(" \cC /#/ \#\ Cc/  "," cCC.aA.b.Aa.CCc  "),
("  `c[##] [##]c'   ","  CcAaa.b.aaAcC   "),
("    [__]v[__]     ","    ddddbdddd     "),
]
# idle2: breathing - cape sways, slight
F['idle2']=[
("      _vVv_       ","      hhhhh       "),
("     /VVVVV\      ","     hhhhhhh      "),
("    (V\o_o/V)     ","    hhHeseHhh     "),
("     |  ,  |      ","     HssSssH      "),
("      \ - /       ","      SsmsS       "),
("   _.=[#@#]=._    ","   cCaaagaaaCc    "),
("  /c(O|#W#|O)c\   ","  ccaAawgwaAacc   "),
("  cc |[#|#]| cC\  ","  ccAawwkwwaAcCc  "),
(" /cc ||_@_|| cC|  "," cccaAkkgkkAacCc  "),
(" |cC |#|H|#| Cc|  "," cCC.AwwbwwA.CCc  "),
(" |cC |#|H|#| Cc\  "," cCC.AwwbwwA.CCc  "),
(" |cC /#/ \#\ Cc|  "," cCC.aA.b.Aa.CCc  "),
(" `cc[##] [##]cc'  "," CccAaa.b.aaAccC  "),
("    [__]v[__]     ","    ddddbdddd     "),
]
F['walk1']=[
("      _vVv_       ","      hhhhh       "),
("     /VVVVV\      ","     hhhhhhh      "),
("    (V\o_o/V)     ","    hhHeseHhh     "),
("     |  ,  |      ","     HssSssH      "),
("      \ - /       ","      SsmsS       "),
("   _.=[#@#]=._    ","   cCaaagaaaCc    "),
("  /c(O|#W#|O)c\   ","  ccaAawgwaAacc   "),
(" /cc/|[#|#]|\cC\  "," cccaAawwwwaAcCc  "),
(" |cc|||_@_|||cC|  "," cccaAkkgkkAaacCc "),
(" |cC(]|#W#|[)Cc\  "," cCCaAwwwwwaACCc  "),
(" |cC  |#/ \#\ Cc\ "," cCC..Aw.  waA.Cc "),
("  \C  /#/  [#]Cc| ","  CC..aA...aaACc  "),
("   `[##]   [##]'  ","    Aaaa...aaAA   "),
("    [__]    [_]   ","    dddd....ddd   "),
]
F['walk2']=[
("      _vVv_       ","      hhhhh       "),
("     /VVVVV\      ","     hhhhhhh      "),
("    (V\o_o/V)     ","    hhHeseHhh     "),
("     |  ,  |      ","     HssSssH      "),
("      \ - /       ","      SsmsS       "),
("   _.=[#@#]=._    ","   cCaaagaaaCc    "),
("  /c(O|#W#|O)c\   ","  ccaAawgwaAacc   "),
(" /cc/|[#|#]|\cC\  "," cccaAawwwwaAcCc  "),
(" |cc|||_@_|||cC|  "," cccaAkkgkkAaacCc "),
(" /cC(]|#W#|[)Cc|  "," cCCaAwwwwwaACCc  "),
("/cC /#/ \#|  Cc|  ","cCC.Aw. .wA..Cc   "),
("|Cc[#]  \#\  Cc/  ","CCcaaA...Aa..Cc   "),
(" `[##]   [##]c'   "," AaaA....aaaAc    "),
("  [_]    [__]     ","  ddd....dddd     "),
]
F['atk1']=[  # wind-up: sword raised high on the right
("             /\   ","             bb   "),
("      _vVv_  ||   ","      hhhhh  bb   "),
("     /VVVVV\ ||   ","     hhhhhhh bb   "),
("    (V\o_o/V)||   ","    hhHeseHhhbb   "),
("     |  ,  | ||   ","     HssSssH bb   "),
("      \ o / =##=  ","      SsmsS gkkg  "),
("   _.=[#@#]=(@@)  ","   cCaaagaaaAkkA  "),
("  /c(O|#W#|O)/c\  ","  ccaAawgwaAaAcc  "),
(" /cc |[#|#]|  cC\ "," cccAawwkwwa  cCc "),
(" |cc ||_@_||  cC| "," cccaAkkgkkA  cCc "),
(" |cC |#W#W#|  Cc| "," cCC.AwwwwwA. CCc "),
(" \cC /#/ \#\  Cc/ "," cCC.aA...Aa. CCc "),
("  `c[##] [##]c'   ","  CcAaa...aaAcC   "),
("    [__] [__]     ","    dddd.dddd     "),
]
F['atk2']=[  # slash: sword swung to the right with arc
("      _vVv_   .   ","      hhhhh   x   "),
("     /VVVVV\    ~.","     hhhhhhh    yx"),
("    (V\o_o/V)    )","    hhHeseHhh    y"),
("     |  ,  |    ~)","     HssSssH    zy"),
("      \ o /      )","      SsmsS      z"),
("   _.=[#@#]=.__/~ ","   cCaaagaaAAkbbz "),
("  /c(O|#W#|O)==bb>","  ccaAawgwaAkkbbb "),
(" /cc |[#|#]| `-~' "," cccAawwwwwa  zyz "),
(" |cc ||_@_|| Cc|  "," cccaAkkgkkA CCc  "),
(" |cC |#W#W#| Cc|  "," cCC.AwwwwwA.CCc  "),
(" \cC /#/ \#\ Cc/  "," cCC.aA...Aa.CCc  "),
("  `[##]   [##]'   ","   Aaaa...aaaA    "),
("   [__]   [__]    ","   dddd...dddd    "),
("                  ","                  "),
]
W=max(len(c) for f in F.values() for c,_ in f)
out={}
for k,f in F.items():
    rows=[]
    for i,(c,m) in enumerate(f):
        c=c.ljust(W); m=m.ljust(W)
        assert len(c)==len(m)==W,(k,i,len(c),len(m))
        rows.append([c,m])
    out[k]=rows
json.dump({'palette':P,'frames':out,'w':W,'h':max(len(f) for f in F.values())},open('sprite.json','w'),ensure_ascii=False)
# preview
from PIL import Image,ImageDraw,ImageFont
fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',22)
cw,ch=13,24
keys=list(out)
img=Image.new('RGB',((W*cw+20)*len(keys),15*ch),(10,12,20)); d=ImageDraw.Draw(img)
for fi,k in enumerate(keys):
    ox=fi*(W*cw+20)
    for y,(c,m) in enumerate(out[k]):
        for x in range(W):
            fg,bg=P.get(m[x],(None,None)) if m[x]!=' ' else (None,None)
            if bg: d.rectangle([ox+x*cw,y*ch,ox+x*cw+cw-1,y*ch+ch-1],fill=bg)
            if fg and c[x]!=' ': d.text((ox+x*cw,y*ch),c[x],fill=fg,font=fnt)
img.save('sprite_pv.png')
print(W)
