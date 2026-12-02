from PIL import Image, ImageDraw, ImageFont
A='/mnt/user-data/attachments/3bbf3b9f-743d-5b38-8ab3-4deec1493217/'
FD="/home/claude/ads/fonts/Mukta-{}.ttf"
def F(w,s): return ImageFont.truetype(FD.format(w), s, layout_engine=ImageFont.Layout.RAQM)
NAVY=(20,33,61); OR=(232,116,42); FIN=(247,147,30); PICK=(31,95,168); WHITE=(255,255,255)
def logo(d,x,y,s=44):
    d.text((x,y),"Fin",font=F('ExtraBold',s),fill=FIN); w=d.textlength("Fin",font=F('ExtraBold',s))
    d.text((x+w,y),"Pick",font=F('ExtraBold',s),fill=PICK)
def fit(d,t,w,maxs,minw='ExtraBold'):
    for s in range(maxs,30,-2):
        if d.textlength(t,font=F(minw,s))<=w: return s
    return 30
def photo(src,out,l1,l2,hl=None):
    src_im=Image.open(A+src).convert('RGB').resize((1080,1350))
    im=Image.new('RGB',(1080,1350),src_im.getpixel((900,30))); im.paste(src_im,(0,80))
    # soft white fade top
    ov=Image.new('RGBA',im.size,(0,0,0,0)); od=ImageDraw.Draw(ov)
    for y in range(0,430):
        a=int(215*(1-y/430)**1.3); od.line([(0,y),(1080,y)],fill=(255,255,255,a))
    # bottom navy strip
    od.rectangle([0,1200,1080,1350],fill=NAVY+(245,))
    im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'); d=ImageDraw.Draw(im)
    logo(d,56,40)
    s=min(72,fit(d,max(l1,l2,key=len),968,92))
    d.text((56,104),l1,font=F('ExtraBold',s),fill=NAVY)
    if hl:
        pre,word=l2.split('|'); d.text((56,104+int(s*1.08)),pre,font=F('ExtraBold',s),fill=NAVY)
        d.text((56+d.textlength(pre,font=F('ExtraBold',s)),104+int(s*1.08)),word,font=F('ExtraBold',s),fill=OR)
    else:
        d.text((56,104+int(s*1.08)),l2,font=F('ExtraBold',s),fill=OR)
    d.text((56,1222),"मोफत Health Policy Check",font=F('ExtraBold',44),fill=WHITE)
    d.text((56,1280),"5 सोपे प्रश्न · 1 मिनिट · FinPick expert कडून call",font=F('SemiBold',28),fill=(201,214,232))
    bx=[800,1232,1030,1318]; d.rounded_rectangle(bx,radius=14,fill=OR)
    t="सुरू करा"; tw=d.textlength(t,font=F('ExtraBold',36)); x0=(bx[0]+bx[2]-tw-34)/2; d.text((x0,1240),t,font=F('ExtraBold',36),fill=(26,18,6))
    ax=x0+tw+12; d.polygon([(ax,1262),(ax+20,1275),(ax,1288)],fill=(26,18,6))
    im.save(out,quality=92)
photo('c053482c-image.png','hpc2-office.jpg','नोकरी बदलली?','Office cover पण संपला.')
photo('0037c573-image.png','hpc2-couple.jpg','लग्नानंतरचा पहिला','financial निर्णय: health cover')
photo('83f0b079-image.png','hpc2-family.jpg','एक policy. संपूर्ण family.','Cover पुरेसा आहे का?')
# carousel
q=Image.open(A+'abc68375-image.png').convert('RGB'); W,H=q.size
cards=[((0,0,W//2,H//2),"Room rent limit किती?","Limit पेक्षा महाग room = कमी claim"),
       ((W//2,0,W,H//2),"Waiting period संपला का?","काही आजारांसाठी वर्षं थांबावं लागतं"),
       ((0,H//2,W//2,H),"Co-pay आहे का?","Claim चा काही भाग स्वतः भरावा लागतो?"),
       ((W//2,H//2,W,H),"तुमची policy pass होते का?","1 मिनिटात मोफत check करा")]
for i,(box,t1,t2) in enumerate(cards,1):
    c=q.crop(box).resize((1080,1080)); bg=Image.new('RGB',(1080,1080),c.getpixel((20,20)))
    icon=c.resize((640,640)); bg.paste(icon,(220,120))
    d=ImageDraw.Draw(bg); logo(d,48,36,40); d.text((960,40),f"{i}/4",font=F('SemiBold',32),fill=(201,214,232))
    s=fit(d,t1,984,72); d.text((48,780),t1,font=F('ExtraBold',s),fill=WHITE)
    d.text((48,780+int(s*1.2)),t2,font=F('SemiBold',38),fill=(247,163,92) if i==4 else (201,214,232))
    bg.save(f'hpc2-card{i}.jpg',quality=92)
# preview sheet
ps=[Image.open(f).resize((432,540)) for f in ['hpc2-office.jpg','hpc2-couple.jpg','hpc2-family.jpg']]
cs=[Image.open(f'hpc2-card{i}.jpg').resize((324,324)) for i in range(1,5)]
sh=Image.new('RGB',(1320,900),'white')
for i,p in enumerate(ps): sh.paste(p,(i*444,0))
for i,c in enumerate(cs): sh.paste(c,(i*330,560))
sh.save('preview.jpg',quality=88)
