from PIL import Image, ImageDraw, ImageFont
FD="/home/claude/ads/fonts/Mukta-{}.ttf"
def F(w,s): return ImageFont.truetype(FD.format(w), s, layout_engine=ImageFont.Layout.RAQM)
def fillrows(im,y0,y1,x0=30,x1=1065):
    px=im.load()
    for y in range(y0,y1):
        L=px[20,y]; R=px[1072,y]
        for x in range(x0,x1):
            t=(x-20)/1052
            px[x,y]=tuple(int(L[i]*(1-t)+R[i]*t) for i in range(3))
def fit(lines,w,target):
    d=ImageDraw.Draw(Image.new('RGB',(10,10)))
    for s in range(120,40,-1):
        if max(d.textlength(t,font=F(w,s)) for t in lines)<=target: return s
    return 40
V={'a':("लग्नानंतरचा पहिला","financial निर्णय.","Hospital bill कोण भरणार? आधीच ठरवा."),
   'b':("तुमच्या family चं","health cover पुरेसं आहे?","1 मिनिटात तपासा, मोफत."),
   'c':("फक्त office चं","health cover आहे?","नोकरी बदलली, की cover संपतं.")}
for k,(l1,l2,sub) in V.items():
    im=Image.open('satlive-ad4-nikhil-office-v3.jpg').convert('RGB')
    band=im.getpixel((1060,1170))
    fillrows(im,48,365)
    d=ImageDraw.Draw(im)
    d.text((64,55),"FinPick Health Policy Check",font=F('Bold',34),fill=(242,163,101))
    s=min(88,fit([l1,l2],'ExtraBold',940))
    d.text((64,108),l1,font=F('ExtraBold',s),fill=(255,255,255))
    d.text((64,108+int(s*1.15)),l2,font=F('ExtraBold',s),fill=(255,255,255))
    y=108+int(s*2.35)
    d.text((64,y),sub,font=F('SemiBold',38),fill=(255,214,170))
    # band
    for yy in range(1160,1274):
        for xx in range(0,1080): im.putpixel((xx,yy),band)
    d.text((64,1170),"1 मिनिट · 5 सोपे प्रश्न · मोफत Policy Check",font=F('ExtraBold',42),fill=(20,33,61))
    d.text((64,1226),"निखिल गौड यांच्या मार्गदर्शनाखाली FinPick expert कडून मोफत call",font=F('SemiBold',30),fill=(20,33,61))
    im.save(f'hpc-{k}.jpg',quality=93); print(k,s,y)
