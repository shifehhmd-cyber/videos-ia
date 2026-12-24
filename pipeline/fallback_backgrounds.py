import sys, random, math
from PIL import Image, ImageDraw, ImageFilter
W,H=1080,1920
def stars(d,n,seed):
    r=random.Random(seed)
    for _ in range(n):
        x,y=r.randrange(W),r.randrange(H); b=r.randint(120,255); s=r.choice([1,1,1,2,2,3])
        d.ellipse([x,y,x+s,y+s],fill=(b,b,b))
def earth(img,cx,cy,R,seed):
    r=random.Random(seed)
    e=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(e)
    d.ellipse([cx-R,cy-R,cx+R,cy+R],fill=(30,90,170,255))
    for _ in range(40):
        a=r.uniform(0,2*math.pi); rr=r.uniform(0,R*0.85); x=cx+rr*math.cos(a); y=cy+rr*math.sin(a); s=r.uniform(R*0.05,R*0.22)
        d.ellipse([x-s,y-s*0.6,x+s,y+s*0.6],fill=r.choice([(60,120,60,255),(235,240,250,230),(240,245,255,200)]))
    e=e.filter(ImageFilter.GaussianBlur(3))
    mask=Image.new("L",(W,H),0); ImageDraw.Draw(mask).ellipse([cx-R,cy-R,cx+R,cy+R],fill=255)
    sh=Image.new("L",(W,H),0); ImageDraw.Draw(sh).ellipse([cx-R+R*0.55,cy-R-R*0.1,cx+R+R*0.75,cy+R+R*0.1],fill=200)
    sh=sh.filter(ImageFilter.GaussianBlur(R*0.15))
    img.paste(e,(0,0),mask)
    dark=Image.new("RGB",(W,H),(0,0,0)); img.paste(dark,(0,0),Image.composite(sh,Image.new("L",(W,H),0),mask))
def moon_horizon(img,top,seed):
    r=random.Random(seed); d=ImageDraw.Draw(img)
    d.ellipse([-W*1.5,top,W*2.5,top+W*4],fill=(105,102,98))
    for _ in range(260):
        x=r.randrange(W); y=r.randrange(int(top+30),H); s=r.randint(4,40)*(y-top)/(H-top+1)+3
        c=r.randint(70,130); d.ellipse([x-s,y-s*0.35,x+s,y+s*0.35],outline=(c,c,c),fill=(c-8,c-8,c-8))
    return img
kind,out=sys.argv[1],sys.argv[2]
img=Image.new("RGB",(W,H),(2,3,8)); d=ImageDraw.Draw(img); stars(d,900,hash(kind)%999)
if kind=="earthrise":
    earth(img,560,820,170,1); moon_horizon(img,1180,2)
elif kind=="moon":
    R=420; cx,cy=540,1250
    m=Image.new("L",(W,H),0); ImageDraw.Draw(m).ellipse([cx-R,cy-R,cx+R,cy+R],fill=255)
    tex=Image.new("RGB",(W,H),(150,148,142)); td=ImageDraw.Draw(tex); rr=random.Random(5)
    for _ in range(220):
        x,y=rr.randrange(cx-R,cx+R),rr.randrange(cy-R,cy+R); s=rr.randint(6,60); c=rr.randint(95,135); td.ellipse([x-s,y-s,x+s,y+s],fill=(c,c,c-4))
    tex=tex.filter(ImageFilter.GaussianBlur(4)); img.paste(tex,(0,0),m)
    sh=Image.new("L",(W,H),0); ImageDraw.Draw(sh).ellipse([cx-R-R*0.6,cy-R-40,cx+R-R*0.6,cy+R+40],fill=220); sh=sh.filter(ImageFilter.GaussianBlur(60))
    img.paste(Image.new("RGB",(W,H),(0,0,0)),(0,0),Image.composite(sh,Image.new("L",(W,H),0),m))
else:
    earth(img,540,900,330,3)
img.save(out,quality=92)
