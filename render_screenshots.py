from PIL import Image,ImageDraw,ImageFont
import math,random
W,H,HOR=1280,720,330
def font(sz,bold=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        try:return ImageFont.truetype(p,sz)
        except:pass
    return ImageFont.load_default()
def lerp(a,b,t):return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
def scene(mode):
    im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im,'RGBA');random.seed(20261221)
    stops=[(0,(28,42,94)),(.42,(122,74,126)),(.62,(232,131,90)),(.72,(247,178,103)),(1,(44,74,62))]
    for y in range(H):
        t=y/H
        for i in range(len(stops)-1):
            if stops[i][0]<=t<=stops[i+1][0]:
                c=lerp(stops[i][1],stops[i+1][1],(t-stops[i][0])/(stops[i+1][0]-stops[i][0]));break
        d.line([(0,y),(W,y)],fill=c)
    # sun glow
    for r,a in [(240,40),(150,70),(80,110)]:
        d.ellipse([W*.72-r,HOR-70-r,W*.72+r,HOR-70+r],fill=(255,180,100,a))
    d.ellipse([W*.72-34,HOR-104,W*.72+34,HOR-36],fill=(255,233,184))
    for i in range(26):
        x,y,s=random.random()*W,30+random.random()*210,.5+random.random()*1.4
        d.ellipse([x-70*s,y-17*s,x+70*s,y+17*s],fill=(255,220,205,140))
        d.ellipse([x+44*s-48*s,y+6*s-13*s,x+44*s+48*s,y+6*s+13*s],fill=(255,220,205,140))
    # valley
    for y in range(HOR,H):
        d.line([(0,y),(W,y)],fill=lerp((74,107,79),(23,48,31),(y-HOR)/(H-HOR)))
    # river
    pts=[]
    for i in range(21):
        z=i*130+60;s=520/max(60,z);x=W/2+math.sin(z*.0016)*240*s;y=HOR+330*s;pts.append((x,y))
    d.line(pts,fill=(160,220,255,160),width=4)
    # peaks
    for i in range(40):
        z=200+i*240;side=1 if i%2 else -1;s=520/z;bx=W/2+side*560*s;by=HOR+340*s
        w=(180+random.random()*220)*s;h=(90+random.random()*170)*s
        if by<HOR+4:continue
        d.polygon([(bx-w,by),(bx,by-h),(bx+w,by)],fill=(51,65,94) if side<0 else (61,74,99))
        d.polygon([(bx-w*.18,by-h*.82),(bx,by-h),(bx+w*.18,by-h*.82),(bx,by-h*.7)],fill=(255,240,225,220))
    def proj(x,y,z):
        s=520/max(60,z);return W/2+x*s,HOR+y*s,s
    if mode=='final':
        a=proj(-95,340,150);b=proj(95,340,150);c=proj(46,340,1500);e=proj(-46,340,1500)
        d.polygon([(a[0],a[1]),(b[0],b[1]),(c[0],c[1]),(e[0],e[1])],fill=(34,38,46))
        for i in range(9):
            z=190+i*150
            for sx in(-95,95):
                x,y,s=proj(sx,340,z);r=max(2,7*s);d.ellipse([x-r,y-r,x+r,y+r],fill=(255,217,77))
        m1=proj(0,340,150);m2=proj(0,340,1500);d.line([m1[:2],m2[:2]],fill=(255,255,255),width=4)
    # storms
    for (sx,sy,sz) in [(-330,-60,1400),(300,40,2100)]:
        x,y,s=proj(sx,sy,sz);r=95*s
        for ox,oy,os_ in [(0,0,1),(-.6,.15,.7),(.6,.12,.75),(0,-.35,.72)]:
            d.ellipse([x+ox*r-r*os_,y+oy*r-r*.48*os_,x+ox*r+r*os_,y+oy*r+r*.48*os_],fill=(38,44,72,225))
        d.line([(x,y+r*.2),(x-r*.18,y+r*.62),(x+r*.05,y+r*.62),(x-r*.12,y+r)],fill=(255,230,120),width=max(2,int(4*s)))
    # rings
    rings=[(0,-20,420,True),(-150,60,1050,False),(170,-90,1700,False),(-60,-140,2400,False)]
    if mode=='menu':rings=rings[1:]
    for (rx,ry,rz,nxt) in reversed(rings):
        x,y,s=proj(rx,ry,rz);rad=64*s;col=(255,217,77) if nxt else (255,154,61)
        d.ellipse([x-rad,y-rad,x+rad,y+rad],outline=col,width=max(3,int(9*s)))
        if nxt:d.text((x,y-rad-26),'▼',font=font(22),fill=(255,255,255),anchor='mm')
    # plane (chase view)
    x,y=W/2,H*.66
    d.polygon([(x-268,y+26),(x-120,y-6),(x+120,y-6),(x+268,y+26),(x+120,y+44),(x-120,y+44)],fill=(216,84,54))
    for wx in(-238,-196,196,238):d.ellipse([x+wx-15,y+17,x+wx+15,y+31],fill=(255,243,214))
    d.polygon([(x-14,y+86),(x,y+28),(x+14,y+86),(x+64,y+104),(x+58,y+118),(x-58,y+118),(x-64,y+104)],fill=(184,58,46))
    d.ellipse([x-40,y-70,x+40,y+122],fill=(240,205,150))
    d.pieslice([x-41,y+40,x+41,y+92],0,180,fill=(232,93,61))
    d.ellipse([x-27,y-58,x+27,y+22],fill=(32,48,77))
    d.ellipse([x-21,y-54,x+5,y-14],fill=(170,225,255,190))
    d.ellipse([x-11,y-17,x+11,y+5],fill=(242,196,155))
    d.pieslice([x-12,y-25,x+12,y-1],180,360,fill=(122,74,33))
    for sx in(-52,52):
        d.ellipse([x+sx-17,y+22,x+sx+17,y+66],fill=(138,98,56))
        d.text((x+sx,y+44),'✉',font=font(16),fill=(255,255,255),anchor='mm')
    d.ellipse([x-86,y-79,x+86,y-53],outline=(255,255,255,120),width=5)
    for off in(-248,248):
        d.line([(x+off,y+30),(x+off*1.15,y+150),(x+off*1.3,y+270)],fill=(255,255,255,110),width=4)
    # HUD
    if mode!='menu':
        for (gx,label,val,unit) in [(86,'SPEED','118','kt'),(222,'ALTITUDE','1240','ft'),(W-86,'HEADING','090°','')]:
            gy=H-86;d.ellipse([gx-62,gy-62,gx+62,gy+62],fill=(10,16,32,185),outline=(255,255,255,140),width=2)
            d.text((gx,gy-2),val,font=font(25),fill=(255,217,77),anchor='mm')
            d.text((gx,gy+20),label,font=font(11),fill=(207,227,255),anchor='mm')
            d.text((gx,gy-46),unit,font=font(10),fill=(143,182,221),anchor='mm')
        d.rounded_rectangle([W/2-190,18,W/2+190,82],14,fill=(10,16,32,160))
        d.text((W/2,42),'SCORE 640' if mode=='flight' else 'SCORE 1820',font=font(30),fill=(255,255,255),anchor='mm')
        d.text((W/2,68),'Rings 6/14   Hull ♥♥♥' if mode=='flight' else 'Rings 14/14   Hull ♥♥♥',font=font(16),fill=(255,217,160),anchor='mm')
        d.text((W/2,128),'Thread the ember rings!' if mode=='flight' else 'Final approach — centre, descend, slow',font=font(30),fill=(255,255,255),anchor='mm',stroke_width=2,stroke_fill=(0,0,0))
    if mode=='menu':
        d.rectangle([0,0,W,H],fill=(8,12,28,150))
        d.rounded_rectangle([W/2-390,H/2-215,W/2+390,H/2+215],24,fill=(16,24,48,240),outline=(255,179,71),width=3)
        d.text((W/2,H/2-150),'EMBER POST',font=font(58),fill=(255,217,77),anchor='mm')
        lines=['Valley Mail Run — dusk delivery flight','','Thread 14 ember rings, dodge storm cells,','then land on the lit strip: centre, low, slow.','','Steer: arrows / WASD / mouse / touch','Shift boost · Ctrl slow · P pause · M mute','','▶  Press Enter or click to take off']
        for i,l in enumerate(lines):d.text((W/2,H/2-80+i*36),l,font=font(22),fill=(234,242,255),anchor='mm')
    return im
import os
out=os.path.expanduser('~/workspace/goals/10/hidden_files/makefun-flight/screenshots')
scene('menu').save(out+'/01-menu.png');scene('flight').save(out+'/02-flight.png');scene('final').save(out+'/03-final-approach.png')
print('rendered 3')
