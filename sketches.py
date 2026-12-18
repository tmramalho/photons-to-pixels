"""Illustrations for the intuitive introductions. All coordinates in points from top left."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics as fonts
from pathlib import Path
import matplotlib as mpl
from math import cos, sin, atan2, pi, sqrt, exp
import numpy as np
from scipy.special import j1
for name,ending in [('Reg',''),('Bold','-Bold')]:
    fonts.registerFont(TTFont(name,str(Path(mpl.get_data_path())/'fonts'/'ttf'/('DejaVuSans'+ending+'.ttf'))))
D,T,R,B,G,L,W,F,Y='#112D40','#006F70','#B04423','#2A6395','#496473','#CBE9E6','#FFFFFF','#EFF6F6','#F8DCC6'
def col(color):return HexColor(color)
def box(x,y,w,h,fill=W,stroke=None,r=0):
    c.setLineWidth(1);c.setStrokeColor(col(stroke or fill));c.setFillColor(col(fill))
    c.roundRect(x,H-y-h,w,h,r,stroke=int(bool(stroke)),fill=1)
def txt(x,y,s,color=D,size=11,align='center',weight=0,width=414):
    s=str(s);f='Bold' if weight else 'Reg'
    size=min(size,size*width/max(1,fonts.stringWidth(s,f,size)))
    if size<8.95:print(name,round(size,1),s)
    w=fonts.stringWidth(s,f,size)
    left=x-w*dict(center=.5,right=1,left=0)[align]
    assert left>0 and left+w<420 and y>4 and y<H-2,(name,s,left,y)
    c.setFillColor(col(color));c.setFont(f,size)
    dict(center=c.drawCentredString,left=c.drawString,right=c.drawRightString)[align](x,H-y-size*.34,s)
def line(x,y,a,b,color=D,w=1.5,dash=False):
    c.setStrokeColor(col(color));c.setLineWidth(w)
    c.setDash([4,3] if dash else []);c.line(x,H-y,a,H-b);c.setDash([])
def path(points,color=T,w=1.7,fill=False):
    p=c.beginPath()
    for j,(x,y) in enumerate(points):(p.lineTo if j else p.moveTo)(x,H-y)
    c.setLineWidth(w);c.setStrokeColor(col(color));c.setFillColor(col(color))
    if fill:p.close()
    c.drawPath(p,stroke=int(not fill),fill=int(fill))
def arr(x,y,a,b,color=R,w=1.7,dash=False):
    u=atan2(b-y,a-x)
    line(x,y,a-4*cos(u),b-4*sin(u),color,w,dash)
    path([(a,b)]+[(a-7*cos(v),b-7*sin(v)) for v in (u-.48,u+.48)],color,fill=True)
def dot(x,y,color=T,r=3):
    c.setFillColor(col(color));c.circle(x,H-y,r,stroke=0,fill=1)
def tag(x,y,s,w=90,h=28,bg=W,color=D):
    box(x-w/2,y-h/2,w,h,bg,None,3)
    txt(x,y,s,color,11,weight=1,width=w-7)
def start(key,height):
    global c,H,name
    H=height;name=key
    c=canvas.Canvas('fig/intro-'+key+'.pdf',pagesize=(420,H),invariant=1)
    c.setTitle(key);box(0,0,420,H,F,None,6)
def end():c.save()
def head(y,a,b=''):
    txt(14,y,a,T,11.3,'left',1);txt(406,y,b,G,10.8,'right')
def switch(x,y,on=True):
    line(x-17,y,x-9,y);line(x+9,y,x+17,y)
    dot(x-9,y,D,2);dot(x+9,y,D,2)
    line(x-9,y,x+9,y if on else y-11,R,2)
def bars(k,rows,maximum,unit='',title=''):
    y=40 if title else 19
    start(k,y+len(rows)*27-7)
    if title:head(17,title,unit)
    for j,row in enumerate(rows):
        label,n,s=row[:3];color=row[3] if len(row)>3 else T
        txt(109,y,label,D,11,'right',width=100)
        box(118,y-6,203,12,W);box(118,y-6,203*n/maximum,12,color)
        txt(331,y,s,color,11,'left',1,77);y+=27
    end()
def steps(k,*rows):
    start(k,len(rows)*59+5)
    for j,(title,*vals) in enumerate(rows):
        y=15+j*59;head(y,title)
        dx=400/len(vals)
        for i,v in enumerate(vals):
            x=10+dx*(i+.5)
            tag(x,y+24,v,dx-23,26,L if i==len(vals)-1 else W)
            if i:arr(x-dx/2-9,y+24,x-dx/2+9,y+24)
    end()
def train(y,times,label,right):
    txt(13,y,label,D,11,'left',1,width=71)
    line(93,y,344,y,G,.8)
    for t in times:line(93+t*251,y-10,93+t*251,y+10,T,2.4)
    txt(403,y,right,T,11,'right',1)
def grid(x,y,n,m,p,fn):
    for j in range(m):
        for i in range(n):
            box(x+i*p,y+j*p,p-1,p-1,fn(i,j))
def tracks(key,title,rows,span):
    start(key,len(rows)*26+50);head(17,title,'Time →')
    for i,(label,ranges) in enumerate(rows):
        y=43+26*i;txt(103,y,label,D,11,'right',width=92)
        line(114,y,402,y,G,.7)
        for a,b,co in ranges:box(114+288*a/span,y-7,288*(b-a)/span,14,co)
    end()

# Light and matter
start('arrivals',127);head(17,'One pixel, two exposures','Each tick is an arrival')
train(47,[.06,.09,.22,.53,.60,.81,.95],'First','7')
train(76,[.1,.31,.36,.45,.65],'Second','5')
line(93,92,93,100);line(344,92,344,100);line(93,96,344,96)
txt(218,113,'Shutter open for the same time',G)
end()
start('wavelength',120);head(17,'Same distance travelled','Wave crests')
for j,(n,l) in enumerate([(4,'Red'),(6,'Blue')]):
    y=49+39*j;co=[R,B][j]
    txt(15,y,l,co,11,'left',1)
    line(69,y,345,y,G,.6)
    path([(69+x*276,y-14*sin(x*2*pi*n)) for x in np.linspace(0,1,200)],co)
    txt(378,y,n,co,12,weight=1)
end()
start('losses',121);head(16,'One possible exposure','20 incoming photons')
for i in range(20):
    x=20+i*20;dot(x,40,B,4)
    arr(x,49,x,69 if i%5 else 61,T if i%5 else R,1)
    if i%5:dot(x,77,T,4)
    else:txt(x,76,'×',R,16,weight=1)
txt(210,102,'16 collected electrons     /     4 missed detections',D)
end()
start('bands',149)
for j,title in enumerate(['Enough energy','Below the gap']):
    x=12+j*207;txt(x+94,17,title,D,11.7,weight=1)
    for y,l in [(34,'Mobile states'),(107,'Occupied states')]:
        box(x,y,188,25,L if y==34 else Y);txt(x+78,y+12,l)
    dot(x+155,117,D,4)
    arr(x+155,110,x+155,48 if j==0 else 77,T if j==0 else R)
    txt(x+77,82,'Gap' if not j else 'No final state',G)
    if not j:dot(x+155,45,T,4)
    else:txt(x+155,69,'×',R,16)
end()
start('absorb',145);head(17,'Cross section of silicon','Light enters from the left')
box(94,33,260,94,L)
for j,(l,m,co) in enumerate([('Blue',124,B),('Red',232,R),('Infrared',392,G)]):
    y=50+30*j;txt(13,y,l,co,11,'left',1)
    arr(75,y,m-3,y,co)
    if j<2:dot(m,y,co,5)
line(94,30,94,130);line(354,30,354,130)
end()
start('vacancy',128);head(16,'An electron fills the empty state')
for j in range(2):
    y=46+j*53;txt(15,y,['Before','After'][j],G,11,'left')
    for i in range(6):
        x=92+i*58;box(x-17,y-14,34,28,W,T,3)
        if i!=3-j:dot(x,y,T,5)
        else:txt(x,y,'+',R,16)
arr(211,66,260,66);arr(260,119,211,119,B)
txt(199,67,'Electron',R,10,'right');txt(272,118,'Hole',B,10,'left')
end()
start('junction',146);head(16,'A photon frees an electron and leaves a hole')
box(15,37,136,87,Y);box(151,37,118,87,W);box(269,37,136,87,L)
txt(83,53,'p side',R,11,weight=1);txt(337,53,'n side',T,11,weight=1)
arr(258,52,161,52,G);txt(210,68,'Field',G,10)
dot(220,88,T,4);dot(200,88,R,4);arr(191,88,90,88,R);arr(229,88,330,88,T)
txt(83,107,'Hole',R);txt(337,107,'Electron',T)
end()
def well(key,frames):
    start(key,97*len(frames)+5)
    for j,(title,open_,a,b) in enumerate(frames):
        y=j*97;head(y+17,title)
        line(21,y+36,21,y+78);line(21,y+78,204,y+78);line(216,y+78,399,y+78);line(399,y+36,399,y+78)
        path([(204,y+78),(204,y+(77 if open_ else 38)),(216,y+(77 if open_ else 38)),(216,y+78)],R,2)
        for off,n in [(32,a),(230,b)]:
            for i in range(n):dot(off+(i%12)*14,y+71-i//12*10,T,3.7)
        if open_:arr(165,y+48,255,y+48)
    end()
well('well',[('1   Charge collects on the left',0,14,0),('2   The barrier falls and charge moves right',1,4,10),('3   The barrier rises again',0,0,14)])
start('wander',138);head(16,'Two landing sites','Top view')
for i in range(2):
    box(12+i*200,32,196,92,W);tag(111+i*200,78,'A' if not i else 'B',45,34,L)
line(210,31,210,126,G,1,True)
path([(193,48),(174,60),(181,67),(148,61),(153,76)],T)
arr(153,76,135,78,T);dot(193,48,D)
path([(193,98),(215,94),(227,110),(233,86),(248,97)],R)
arr(248,97,285,78,R);dot(193,98,D);end()
start('scatter',131);head(17,'Short exposures','Each dot is one electron')
for j,n in enumerate([4,2,3,1,6,2,4,2]):
    x=36+j*50;box(x-19,36,38,62,W)
    for i in range(n):dot(x,91-i*9,T,3.4)
    txt(x,113,n,D,11,weight=1)
end()
bars('fraction',[('4 electrons',.5,'50%'),('100 electrons',.1,'10%'),('10,000',.01,'1%')],.5,'rms / mean','Relative shot noise')
start('range',110);head(16,'Each step doubles the signal','Electrons')
for j in range(8):
    x=12+49.5*j
    box(x,37,47,31,Y if j in (0,7) else L)
    txt(x+23.5,52,2**j,D,11,weight=1)
txt(36,88,'Noisy',R);txt(210,88,'Middle tones',T);txt(382,88,'Clipped',R)
end()

# Charge, switches and measurement
def packets(key,states,mode=False):
    start(key,123*len(states))
    for j,(caption,rows,out) in enumerate(states):
        y=123*j;head(y+15,caption)
        for m,label in enumerate(['Upper','Lower','Column' if mode else 'Register']):
            b=y+39+30*m
            txt(99,b,label,G,11,'right')
            for i,n in enumerate(rows[m]):
                x=149+i*78
                tag(x,b,n,71,25,Y if n==900 else (L if n else W))
        if mode:
            for i in range(3):
                x=179+i*78
                if rows[2][i]:arr(x,y+67 if j==0 else y+39,x+6,y+98,B,1.3)
            txt(377,y+99,'Copy',B)
        else:
            txt(371,y+41,'Output',G)
            tag(371,y+68,out,65,26,Y if out==900 else W)
            if out:arr(144,y+115,38,y+115)
        if j:line(14,y,406,y,G,.6)
    end()
toprow=[7,60,25];lowrow=[12,900,40];empty=['','','']
packets('ccdshift',[('1   End of exposure',[toprow,lowrow,empty],''),('2   Both rows move down one place',[empty,toprow,lowrow],'')])
packets('ccdread',[('3   First shift left',[empty,toprow,[900,40,'']],12),('4   After reset, the next packet moves left',[empty,toprow,[40,'','']],900)])
packets('active',[('1   The lower row drives the columns',[toprow,lowrow,lowrow],''),('2   The upper row takes its place',[toprow,lowrow,toprow],'')],True)
start('gatefield',156);head(16,'Where the 1,000 electrons went')
tag(74,78,'',119,74)
txt(74,54,'FD',T,12,weight=1)
for i in range(10):dot(39+17.5*(i%5),70+11*(i//5))
txt(74,102,'1,000 electrons',T,10.6)
line(134,77,218,77,T,2);line(218,52,218,105,T,3)
box(222,52,9,53,'#E5A371');line(237,52,237,105,B,4)
arr(237,37,237,53,B);arr(237,105,237,129,B)
txt(237,29,'Power supply',B);txt(237,142,'Column current',B)
txt(173,65,'Gate',T);line(226,100,189,122,R,1);txt(185,124,'Insulator',R,11,'right')
dot(237,108,B);line(237,108,263,108,B);line(263,108,263,75,B);arr(263,75,284,75,B)
tag(346,75,'',120,54);txt(346,65,'Inferred at FD');txt(346,85,'160 mV drop',T,12,weight=1)
txt(74,140,'Signal stays here',T,10.4,weight=1);end()
def pixel(k,frames):
    start(k,119*len(frames))
    for j,(title,tg,rs,sel,a,b) in enumerate(frames):
        y=119*j;head(y+15,title)
        tag(59,y+81,'Diode',88,31,L);tag(180,y+81,'FD',55,31,L)
        txt(59,y+107,a,T,10);txt(180,y+107,b,T,10)
        line(103,y+81,111,y+81);switch(128,y+81,tg);line(145,y+81,153,y+81);txt(128,y+59,'Transfer',R,10)
        line(180,y+65,180,y+42);line(180,y+42,200,y+42)
        switch(217,y+42,rs);line(234,y+42,245,y+42);txt(249,y+42,'Reset supply',R,10,'left')
        line(208,y+81,219,y+81);line(219,y+70,219,y+93,T,2)
        box(222,y+70,5,23,Y);tag(269,y+81,'Buffer',78,31,W)
        line(308,y+81,315,y+81);switch(332,y+81,sel);txt(332,y+59,'Select',R,10)
        line(349,y+81,378,y+81);line(378,y+57,378,y+99,B,2)
        txt(378,y+107,'Column',B,10)
        if j:line(14,y,406,y,G,.5)
    end()
pixel('collect',[('1   Charge builds up while FD resets',0,1,0,'900 electrons','Reset'),('2   The column samples the starting voltage',0,0,1,'900 electrons','Reference')])
pixel('transfer',[('3   The transfer gate conducts',1,0,1,'Emptying','Filling'),('4   The column samples the signal voltage',0,0,1,'Empty','900 electrons')])
start('column',127);head(16,'Two rows share one column wire')
for i in range(2):
    y=52+i*48;tag(84,y,['Top buffer','Bottom buffer'][i],133);line(150,y,182,y)
    switch(199,y,i);line(216,y,280,y);txt(199,y+17,['Off','On'][i],R,10)
line(280,41,280,106,B,2);arr(280,76,319,76,B)
tag(361,76,'Meter',83,29,L);end()
start('resetnoise',130);head(15,'Three resets','Same 5 mV signal')
for i,(a,b) in enumerate([(101,96),(99,94),(102,97)]):
    y=43+i*33;txt(15,y,'Trial '+str(i+1),G,11,'left')
    x=lambda v:98+(v-94)*30
    arr(x(a)-5,y,x(b)+5,y)
    for v,co in [(a,T),(b,B)]:
        dot(x(v),y,co);txt(x(v),y-11,v,co,10)
    txt(403,y,'5 mV',T,11,'right',1)
end()
steps('wrongreset',('The two readings share the same reset','101 mV','96 mV','5 mV'),('A reference from the next reset','99 mV','96 mV','3 mV'))
tracks('samples','Eight samples, one transfer',[('Reference',[(i,i+.5,T) for i in range(4)]),('Transfer',[(4,5,R)]),('Signal',[(i,i+.5,B) for i in range(6,10)])],10)
start('quant',135);head(15,'Same input, two rulers','0 to 1 volt')
for j,n in enumerate([4,8]):
    y=43+j*54;txt(14,y,str(j+2)+' bits',G,11,'left')
    for i in range(n):
        x=74+i*327/n;hit=i==int(.58*n)
        box(x,y-9,327/n-1,27,L if not hit else Y);txt(x+163/n,y+4,i,D,11,weight=1)
    arr(74+.58*327,y+32,74+.58*327,y+14)
end()
start('crossing',146);head(15,'The ramp reaches two pixel voltages','Time →')
line(52,121,396,121);line(52,121,52,33)
for j,(v,l) in enumerate([(.3,'A'),(.7,'B')]):
    y=121-v*90;x=52+340*v
    line(52,y,397,y,[T,B][j]);txt(30,y,l,D,12,weight=1)
    dot(x,y,R);line(x,y,x,122,R,1,True);txt(x,133,['Count 3','Count 7'][j],R,10)
line(52,121,392,31,D,2);end()
steps('black',('Two ways to obtain the same file value','100 e⁻','× 2 DN/e⁻','+ 64','264 DN'),('Half the captured light at twice the gain','50 e⁻','× 4 DN/e⁻','+ 64','264 DN'))
start('flats',127);head(16,'Four sites in two flat fields','Digital numbers')
for j,(l,ns) in enumerate([('First',[101,116,99,102]),('Second',[99,114,101,98]),('Difference',[2,2,-2,4])]):
    y=42+33*j;txt(85,y,l,G,11,'right')
    for i,v in enumerate(ns):tag(134+76*i,y,v,69,27,L if j==2 else Y if i==1 else W)
end()
steps('pairs',('Noise variance from two frames','A and B','A − B','Variance','Half of it'),('The matching brightness measurement','A and B','A + B','Mean','Above black'))
bars('ptc',[('Camera A',31.6,'31.6 DN'),('Camera B',15.8,'15.8 DN')],32,'rms fluctuation','Both average 1,000 DN above black')

# Optical stack, gain and shutter architectures
start('backlight',176)
for j in range(2):
    x=13+203*j;txt(x+95,17,['Front illumination','Back illumination'][j],T,11,weight=1)
    sy=112 if not j else 75;my=78 if not j else 127
    box(x,sy,190,38,L);txt(x+95,sy+26,'Silicon',D)
    for i in (0,1):box(x+128*i,my,62,15,G)
    line(x,58,x+190,58,B,6);txt(x+95,43,'Filter',B)
    arr(x+12,32,x+45,my+1 if not j else sy+12,R)
    arr(x+59,32,x+99,sy+12,T)
    txt(x+95,163,['Metal in light path','Metal behind silicon'][j],G,10.5)
end()
start('chief',146);head(17,'Oblique light near a corner')
for i in range(2):
    x=14+205*i;shift=38*i
    box(x,95,188,25,W);box(x+70,95,48,25,L)
    for q in [70,118]:line(x+q,86,x+q,122,G,1,True)
    line(x+60-shift,52,x+128-shift,52,B,5)
    for dx in [-20,20]:
        line(x+dx+79-shift,30,x+dx+94-shift,52,R);arr(x+dx+94-shift,52,x+132-shift,107,T)
    txt(x+94,133,['Centered microlens','Shifted microlens'][i],D,10.5)
end()
bars('mixing',[('Bright site',100,100),('Dark site',0,0),('After spill',90,90,B),('Neighbor',10,10,B)],100,'electrons','Same total, less contrast')
start('layers',163)
for j,title in enumerate(['One die','Stacked logic','Two-layer pixel']):
    x=12+j*135;txt(x+63,17,title,T,11,weight=1)
    for i in range(4):
        box(x+i*32,40,30,28,L if j<2 else '#A7D9D5')
        if j<2:box(x+i*32+20,40,10,28,Y)
        arr(x+i*32+12,27,x+i*32+12,46,B)
    if j==2:box(x,76,126,30,Y);txt(x+63,91,'Pixel transistors',D,10)
    y=[74,85,119][j]
    box(x,y,126,29,W);txt(x+63,y+14,'Logic')
    if j:
        for a in [16,48,80,112]:
            line(x+a,68,x+a,76 if j==2 else y,T,2)
            if j==2:line(x+a,106,x+a,y,T,2)
txt(77,124,'Side by side',G,10.4);txt(210,132,'Two tiers',G,10.4)
end()
start('bonds',130)
for j in range(2):
    x=19+201*j;txt(x+89,17,['At the perimeter','Across the array'][j],T,11,weight=1)
    for i in range(8):
        for z in range(4):
            a=x+23*i;b=33+22*z;box(a,b,20,19,W)
            if (not j and z==3) or (j and i%2==0 and z%2==0):dot(a+10,b+9,R)
end()
bars('queue',[('1 second',4,'4 frames'),('2 seconds',8,'8 frames'),('3 seconds',12,'12 frames'),('4 seconds',16,'16 frames',R)],16,'16 free slots at start','Writing 10, draining 6 per second')
steps('gainroutes',('Two amplifier paths','One voltage','Two gains','Two codes'),('Two conversion gains at the same node','First voltage','More capacitance','New voltage'))

start('share',245)
for j in range(2):
    y=17+120*j;head(y,['1    Switch open','2    Switch closed'][j],'1,000 electrons in total')
    b=y+77
    for x,w,h in [(55,19,60 if not j else 60/16),(112,285,0 if not j else 60/16)]:
        box(x,b-60,w,60,W)
        if h:box(x,b-h,w,h,T)
        path([(x,b-60),(x,b),(x+w,b),(x+w,b-60)],D,1)
    txt(32,b-35,'FD',T,11,weight=1)
    line(74,b-3,76,b-3);line(110,b-3,112,b-3);switch(93,b-3,j)
    txt(255,b-39,'Extra capacitor',D,11,weight=1);txt(255,b-22,'15 times the capacitance of FD',G,10.4)
    txt(64,b+15,['160 mV','10 mV'][j],T,11,weight=1);txt(255,b+15,['0 mV','10 mV'][j],T,11,weight=1)
line(14,121,406,121,G,.6);end()
start('darkcoat',155);head(16,'A meter that can distinguish 1 mV and stops at 500 mV')
for j,(a,values) in enumerate([('Jacket   /   20 electrons',['3.2 mV','0.2 mV']),('Window   /   4,000 electrons',['640 mV','40 mV'])]):
    x=13+j*201;txt(x+95,42,a,G,10.6,weight=1)
    for n,v in enumerate(values):
        y=55+45*n;box(x,y,192,40,L if n==j else W,None,4)
        txt(x+9,y+20,['FD only','Joined'][n],D,10.5,'left')
        txt(x+181,y+12,v,D,11,'right',1)
        txt(x+181,y+28,'Usable' if n==j else ['Off scale','Too small'][n],T if n==j else R,10.5,'right')
end()
def reset(k,joined,resetting):
    start(k,119);head(17,'During reset' if resetting else 'Second reading','Conducting path' if resetting else 'Reset isolated')
    for x,w,label in [(12,87,'FD'),(148,121,'Extra capacitor'),(318,90,'Supply')]:
        tag(x+w/2,64,label,w,31)
    for i,x in enumerate([123.5,293.5]):
        line(x-24.5,64,x-17,64);line(x+17,64,x+24.5,64)
        switch(x,64,[joined,resetting][i]);txt(x,39,['Join','Reset'][i],R,10.5)
    if resetting:arr(43,91,373,91,R,1.8,True)
    else:line(43,90,240,90,T,2)
    txt(210,106,'Electrons leave through the reset path' if resetting else 'Charge spreads over both storage regions',R if resetting else T,10.6)
    end()
reset('joined',1,0);reset('drain',1,1)
start('branch',126);head(16,'Two gains after one buffer')
tag(50,77,'FD',65,34,L);arr(83,77,121,77,T);tag(164,77,'Buffer',81,34)
line(206,77,225,77,B);line(225,51,225,102,B)
for i in range(2):
    y=51+51*i;arr(225,y,248,y,B);tag(278,y,['× 8','× 1'][i],56,26,L)
    arr(307,y,331,y,B);tag(368,y,['80 mV','10 mV'][i],71,26)
txt(211,65,'',D);txt(170,109,'10 mV output',G,10)
end()
start('spill',227)
for i,(n,s) in enumerate([(3500,0),(7000,0),(7000,35000)]):
    y=76*i;head(y+14,['Halfway to the spill level','At the spill level','At the end of the exposure'][i])
    for x,w,v,cap in [(17,61,n,7000),(105,302,s,35000)]:
        h=29*v/cap;box(x,y+28,w,31,W);box(x,y+59-h,w,h,L)
        path([(x,y+26),(x,y+59),(x+w,y+59),(x+w,y+26)],D,1)
        txt(x+w/2,y+44,format(v,','),D,11,weight=1)
    if i==2:arr(72,y+29,123,y+29,R)
    if i<2:line(12,y+75,408,y+75,G,.5)
end()
steps('overflowpath',('A permitted route during the exposure','Diode','Past TX','FD','Past SG','Store'),('At reset the same storage chain has an exit','FD','Storage gate','Capacitor','Reset supply'))
steps('countonce',('Separate measurement of excess only','7,000 held','+ 35,000 excess','42,000'),('Combined measurement already includes the diode','42,000 total','+ 7,000 again','49,000  ×'))
tracks('spillclock','When is the extra capacity available?',[('Light',[(0,6,B)]),('Diode fills',[(0,1,T)]),('Overflow',[(1,6,R)]),('Readout',[(6.1,7,G)])],7)
tracks('bracket','Exposure windows for two regions',[('Short',[(0,1,R)]),('Long',[(1.5,9.5,T)]),('Single HDR',[(0,8,B)])],10)
start('ghost',135);head(16,'One background, two subject positions')
for j,label in enumerate(['First','Second','Average']):
    y=44+j*34;txt(74,y,label,G,11,'right')
    for i in range(13):
        on=i in ([4],[8],[4,8])[j]
        box(90+i*24,y-12,22,24,('#85AEB3' if j==2 else T) if on else (D if i in [0,12] else W))
end()
tracks('flicker','Two short exposures of a pulsed lamp',[('Lamp on',[(i,i+.5,T) for i in range(0,9,2)]),('Caught it',[(2.1,2.4,B)]),('Missed it',[(3,3.3,R)]),('Long',[(0,8,G)])],9)
start('rowclock',197)
head(16,'Where would you set the global exposure?', 'Time in ms')
for j in range(5):
    x=117+j*64
    txt(x,37,j,G,10)
    line(x,47,x,184,L,.85)
for j,label in enumerate(['Top','¼ height','Middle','¾ height','Bottom','All rows']):
    y=56+j*23
    txt(99,y,label,D,10.5,'right',j==5)
    line(117,y,404,y,G,.6)
    box(117+64*(j if j<5 else 2),y-6,16,12,T if j<5 else R)
end()

start('lean',145)
for j,title in enumerate(['Rolling','Faster shutter','Global']):
    x=12+j*135;txt(x+63,17,title,T,11,weight=1)
    for i in range(8):
        y=33+i*12;box(x,y,125,11,W);box(x+(22+i*10 if j<2 else 57),y,14 if j==0 else 5,11,D)
end()
tracks('hold','Global end, sequential readout',[('All rows',[(0,2,T)]),('Row 1 held',[(2,2.5,B)]),('Row 2 held',[(2,4,B)]),('Row 3 held',[(2,5.5,B)]),('Readout',[(i,i+.85,R) for i in [2.5,4,5.5]])],6.5)
steps('storetypes',('Charge storage','Diode','Shielded well','FD later'),('Voltage storage','FD now','Two samples','Difference'),('Digital storage','Conversion','Stored code','Output later'))
start('pupil',151);head(16,'Where do the two halves of the pupil agree?')
txt(22,39,'R',R,11,weight=1)
txt(22,120,'L',T,11,weight=1)
txt(71,65,'Pupil',G,10,weight=1)
line(39,39,39,122,G,3)
for x,l in [(169,'In front'),(247,'At focus'),(325,'Behind')]:
    line(x,34,x,126,G,1,True);txt(x,136,l)
for v,co in [(42,T),(-42,R)]:
    line(39,80+v,390,80-143/208*v,co,2)
    for x in [169,247,325]:dot(x,80+(247-x)/208*v,co,3.3)
end()
steps('halves',('Unequal light through the two pupil halves','18,000 + 9,000','4,000 each','19,000 spill'),('Equal light through both halves','13,500 + 13,500','4,000 each','19,000 spill'))
tracks('collision','Can one store do both jobs?',[('Old frame',[(0,6,T)]),('New frame',[(2,8,B)]),('Conflict',[(2,6,R)])],8)
bars('traffic',[('One stream',45.36,'45.36'),('Two streams',90.72,'90.72'),('Three streams',136.08,'136.08',R)],136.08,'Gbit/s','54 million sites at 60 fps, 14 bits each')

# The lens and the sampling grid
def rayview(k,pinhole):
    start(k,154);head(15,'A pinhole' if pinhole else 'An ideal thin lens','Two points on a subject')
    line(386,35,386,140,G,3)
    if pinhole:
        line(210,34,210,82,D,6);line(210,92,210,140,D,6)
    else:
        for i in [-1,1]:path([(210+8*i*sin(t*pi),34+106*t) for t in np.linspace(0,1,60)],B,2)
    for j,co in enumerate([R,T]):
        y=54+66*j;dot(34,y,co,4);dot(386,174-y,co,4)
        for v in ([87] if pinhole else [42,87,132]):
            path([(34,y),(210,v),(386,174-y)],co,1.4)
rayview('pinhole',True);end();rayview('focusing',False);end()
def cone(k,wide,y_label):
    start(k,154);head(15,y_label)
    for i in range(2):
        x=20+i*201;h=42 if not i else wide
        line(x,90-h,x,90+h,B,3)
        for d in [-1,1]:line(x,90+d*h,x+174,90-d*h*.45,T,1.5)
        line(x+120,42,x+120,138,G,1,True)
        line(x+158,42,x+158,138,D,1.5)
        line(x+158,90-38/120*h,x+158,90+38/120*h,R,5)
        txt(x+120,32,'Focus',G,10);txt(x+158,143,'Sensor',D,10)
    end()
cone('cones',20,'The same focus error through two pupil sizes')
start('coverage',155);head(15,'The image circle and the sensor corners')
for j in range(2):
    x=110+200*j;dot(x,82,L,53);w=78 if not j else 126
    box(x-w/2,82-w/3,w,w*2/3,'#B2D8D6',T)
    c.setStrokeColor(col(D));c.circle(x,H-82,53,stroke=1,fill=0)
    for dx in [-1,1]:
        for dy in [-1,1]:dot(x+dx*w/2,82+dy*w/3,[T,R][j])
end()
start('perspective',166);head(16,'Same person, same building','Top view')
for i in range(2):
    y=58+i*60;cx=175-140*i
    for a in [-1,1]:line(cx,y,381,y+a*25,G,1,True)
    line(260,y-16,260,y+16,T,5);line(381,y-25,381,y+25,B,5);dot(cx,y,R,5)
    txt(cx+10,y-17,['Near','Far'][i],R,10,'left')
txt(260,145,'Person',T);txt(381,155,'Building',B,10)
end()
start('pupils',136);head(17,'Entrance pupils drawn to scale')
for i,(l,r) in enumerate([('50 mm at f/2',20),('100 mm at f/2',40),('100 mm at f/4',20)]):
    x=74+136*i;dot(x,72,D,r);txt(x,72,str(r*1.25).replace('.0','')+' mm',W,9.6);txt(x,123,l,G,10.5)
end()
steps('equiv',('Smaller format, same position','25 mm','f/2','12.5 mm pupil'),('Twice the width and height','50 mm','f/4','12.5 mm pupil'))
start('phasors',145);head(16,'The fields add before intensity is measured')
for i,l in enumerate(['In step','Opposed']):
    y=55+55*i;txt(15,y,l,D,11,'left',1)
    arr(110,y,154,y,T,2.8);txt(176,y,'+',G,16)
    arr(198+44*i,y,242-44*i,y,B,2.8);txt(266,y,'=',G,16)
    if i:dot(303,y,R);txt(322,y,'Zero',R,11,'left')
    else:arr(303,y,391,y,R,2.8)
end()
start('turns',154);head(16,'Phase across a slit','One full turn')
for i in range(8):
    x=31+51*i;dot(x,74,G,2)
    t=pi*i/4;arr(x,74,x+22*cos(t),74-22*sin(t),T if i<4 else R,2.4)
    txt(x,107,str(i+1),G,10)
for i in range(4):
    x=31+51*i;v=119+7*i;line(x,v,x+204,v,G,.8);dot(x,v,T,2.3);dot(x+204,v,R,2.3)
end()
def gray(f):
    return '#'+('%02x'%int(np.clip(f,0,1)*255))*3
start('airyrings',164);head(15,'One point at a fixed magnification','Green light')
for j,ap in enumerate([4,8,16]):
    x=76+j*134;box(x-58,34,116,101,'#061C2B')
    for t in np.linspace(49,.1,288):
        u=t*3.8317/(ap*2.1);f=abs(2*j1(u)/u)**.66
        co='#%02x%02x%02x'%(int(6+245*f),int(28+223*f),int(43+202*f))
        dot(x,84,co,t)
    txt(x,149,'f/'+str(ap),D,11,weight=1)
end()
start('spots',138);head(17,'Light from adjacent bright threads','Intensity')
x=np.linspace(-3,3,250)
for i,v in enumerate([.98,.56]):
    xx=19+i*200+(x+3)*30;yy=[np.exp(-((x-q*v)/.91)**2) for q in [-1,1]]
    for y,co in zip(yy,[T,B]):path(zip(xx,120-61*y),co,1.4)
    path(zip(xx,120-61*sum(yy)),R,2.1)
    line(xx[0],120,xx[-1],120,G,.7)
end()
def stripes(x,y,width,height,cycles,amp,phase=0):
    for i in range(width):
        box(x+i,y,1.12,height,gray(.5+.5*amp*cos(phase+2*pi*cycles*(i+.5)/width)))
start('patterns',149);head(15,'Equal input contrast','Before and after blur')
for j,f in enumerate([3,8,18]):
    x=13+134*j
    stripes(x,36,124,39,f,.88);stripes(x,81,124,39,f,[.82,.58,.12][j])
    txt(x+62,135,['Coarse','Medium','Fine'][j],D,10.8)
end()
start('average',140);head(17,'Which part of the stripe does one pixel see?')
for i,(n,w) in enumerate([(6,30),(6,60)]):
    y=35+i*53;stripes(29,y,360,31,n,.9,-pi/2)
    for x in range(29,390,w):line(x,y-3,x,y+36,R,1.7)
    for j in range(360//w):box(29+j*w,y+36,w-.4,9,gray(.5 if i else .5+.9/pi*(-1)**j))
end()
steps('contrastloss',('One frequency, three independent blur factors','100% input','Lens × 0.6','Pixel × 0.8','48% left'),('Include a little camera motion','48% left','Motion × 0.5','24% left'))
def aliases(k,step):
    start(k,166);head(16,'The same two fabrics','Point samples')
    for i,f in enumerate([.25,.75]):
        y=58+i*69
        line(25,y,397,y,G,.6)
        p=lambda v:y-23*cos(2*pi*f*v+.45*(1 if not i else -1))
        path([(25+31*v,p(v)) for v in np.linspace(0,12,520)],T if not i else B,1.5)
        for v in np.arange(0,12.001,step):dot(25+31*v,p(v),R,3.4)
    end()
aliases('aliases',1);aliases('resample',.5)
start('pitch',144);head(17,'Same pitch, different widths','Crop from the center')
for j,n in enumerate([10,14]):
    x=18+179*j;grid(x,35,n,6,14,lambda i,m:L if (i+j)%2 else W)
    txt(x+7*n,132,str(n)+' sites',G,10.7)
end()
start('mosaic',142);head(16,'Color samples along a row')
for j in range(4):
    for i in range(12):
        k=(j%2)*2+i%2;tag(34+32*i,45+26*j,'RGGB'[k],29,23,[Y,L,L,'#C9DDEE'][k])
end()

# Complete cameras
start('formats',162);head(16,'Image areas on a common scale','Widths')
for i,(w,h) in enumerate([(13.2,8.8),(23.5,15.6),(36,24)]):
    x=[49,163,323][i]
    box(x-w*2.16,84-h*2.16,w*4.32,h*4.32,[L,'#A1CECE','#77B5BC'][i],T)
    txt(x,84,str(w)+' mm',D,10,weight=1);txt(x,148,['1.0-type','APS-C example','Full frame'][i],G,11)
end()
bars('tele',[('72 mm',16,'16 mm'),('135 mm',30,'30 mm'),('200 mm',200/4.5,'44.4 mm')],45,'Diameter','Entrance pupil at f/4.5')
start('cropbox',152);head(16,'Digital zoom','Half the width and height retained')
grid(18,33,16,8,13,lambda i,j:T if 4<=i<12 and 2<=j<6 else W)
arr(231,83,265,83)
grid(277,53,8,4,16,lambda i,j:T)
txt(335,132,'32 of 128 sites',D,10.5)
end()
start('demosaic',143);head(16,'Missing green at a red site')
for j in range(3):
    for i in range(3):
        n=[[None,20,None],[20,'R',82],[None,21,None]][j][i]
        tag(49+i*60,49+35*j,n if n else 'B',53,29,Y if n=='R' else L if n else '#CDDEEB')
arr(207,50,207,121,T)
txt(224,51,'Vertical pair',T,11,'left',1);txt(224,68,'20 and 21',G,11,'left')
txt(224,99,'Horizontal pair',R,11,'left',1);txt(224,116,'20 and 82',G,11,'left')
end()
start('subpixel',132);head(15,'Two views of the same edge','Scene coordinates')
for j,shift in enumerate([0,15]):
    y=39+j*49;txt(14,y+10,['First','Second'][j],D,11,'left')
    for i in range(10):
        x=83+30*i+shift
        box(x,y,29,24,gray(.16+.75*np.clip((x+30-231)/30,0,1)))
line(231,30,231,119,R,1.7,True);end()
bars('align',[('8 still frames',sqrt(8),'2.83×'),('4 accepted',2,'2.00×'),('1 accepted',1,'1.00×',R)],3,'SNR ratio','Equal independent exposures')
start('edge',155);head(17,'A tilted card','Fractions of a bright pixel')
for j in range(4):
    edge=3.1+j*.25
    for i in range(7):
        v=np.clip(i+1-edge,0,1)
        box(27+35*i,32+j*28,34,27,gray(.14+.82*v))
    txt(292,45+j*28,str(int(round((4-edge)*100)))+'% bright',G,11,'left')
line(27+35*2.975,32,27+35*3.975,144,R,1.5);end()
start('overshoot',147);head(17,'The same boundary with two renderings')
for j in range(2):
    x=24+j*198
    line(x,60,x+172,60,G,.6,True);line(x,111,x+172,111,G,.6,True)
    path([(x+86+v,85.5-25.5*np.tanh(v/(15-9*j))-j*18*np.sin(v/9)*exp(-(v/22)**2)) for v in np.arange(-86,87)],T if not j else R,2)
    txt(x+86,135,['Gentle transition','Bright and dark halos'][j],D,10.6)
end()
start('texture',147);head(15,'Thread positions in three images')
for j,s in enumerate(['Original','Soft','Shifted']):
    y=34+j*37;txt(88,y+12,s,G,11,'right')
    stripes(99,y,303,26,8,[.88,.33,.88][j],pi*j/2 if j==2 else 0)
line(212.6,31,212.6,140,R,1.2,True);end()
start('dies',181);head(16,'Two layouts on identical wafers','Whole dies only')
for j,x in enumerate([110,311]):
    dot(x,94,W,64);p=[14,28][j];n=0
    for a in range(-6,6):
        for b in range(-6,6):
            if (max(abs(a),abs(a+1))*p)**2+(max(abs(b),abs(b+1))*p*.75)**2<=64**2:
                box(x+a*p+1,94+b*.75*p+1,p-2,p*.75-2,L if j==0 else '#75BBC0');n+=1
    txt(x,170,str(n)+' complete rectangles',G,10.5)
end()
start('defects',144);head(16,'Same active area and same three defects')
for j,x in enumerate([19,226]):
    for i in range(4//(j+1)):
        for v in range(4//(j+1)):
            box(x+i*44*(j+1),37+v*24*(j+1),44*(j+1)-2,24*(j+1)-2,L)
    for a,b in [(19,16),(113,37),(56,73)]:dot(x+a,37+b,R,4)
end()
steps('yieldpath',('Illustrative random pairing of two layers','100 starts','80 imagers','72 pairs','~68 pass'))
# Alternative measurements
start('motion',142);head(17,'A bright strip moves two places to the right')
for j,label in enumerate(['Before','After','Events']):
    y=47+j*36;txt(71,y,label,G,11,'right')
    for i in range(10):
        a=2<=i<6;b=4<=i<8
        if j<2:box(86+i*32,y-14,30,28,W if [a,b][j] else D)
        else:tag(101+i*32,y,'+' if b and not a else '−' if a and not b else '',30,28,W if a==b else L if b else Y)
end()
start('thresholds',151);head(17,'One pixel watching a gradual rise','Time →')
for i,l in enumerate(['100','125','156']):
    y=123-37*i;txt(46,y,l,G,11,'right');line(58,y,404,y,G,.7,True)
line(58,123,394,32,T,2)
path([(58,123),(195,123),(195,86),(331,86),(331,49),(395,49)],B,1.6)
for x,y in [(195,86),(331,49)]:dot(x,y,R);line(x,y,x,130,R,1,True);txt(x,140,'ON',R,10)
end()
steps('eventpair',('One threshold crossing on a dim patch','20 to 25','Ratio 1.25','One ON'),('Same proportional change on a brighter patch','40 to 50','Ratio 1.25','One ON'))
start('onebit',136);head(16,'Short exposures','Electrons arriving')
for j,label in enumerate(['Arrivals','Binary','Counting']):
    y=46+33*j;txt(80,y,label,G,11,'right')
    for i,v in enumerate([0,1,1,0,2,0,3,1]):
        x=106+i*40;tag(x,y,'' if not j else int(v>0) if j==1 else v,36,27,Y if v>1 else W)
        if not j:
            for h in range(v):dot(x+(h-(v-1)/2)*9,y,T,3.6)
end()
tracks('dead','A detector that needs time to recover',[('Photons',[(i,i+.1,G) for i in [1,1.9,4,7,7.6]]),('Pulses',[(i,i+.18,T) for i in [1,4,7]]),('Unavailable',[(i,i+2,R) for i in [1,4,7]])],10)
start('tof',128);head(17,'A round trip in 20 nanoseconds')
tag(64,74,'Camera',96,64,L);tag(369,74,'Wall',65,64,W)
arr(117,55,331,55,T);arr(331,94,117,94,B)
txt(225,43,'3 m out',T);txt(225,110,'3 m back',B)
end()
start('depthcolor',161);head(17,'Absorption depth','Overlapping distributions')
for j,(co,w) in enumerate([(B,33),(T,83),(R,161)]):
    path([(51+x,130-87*exp(-x/w)) for x in range(345)],co,2)
    txt(255+54*j,43,['Blue','Green','Red'][j],co,11,weight=1)
line(51,130,398,130);line(51,130,51,33);txt(229,147,'Deeper into silicon →',G,10.4)
end()
steps('inks',('Ink A under two lamps','Visible 50','Infrared 80','Light in IR'),('Ink B under the same lamps','Visible 50','Infrared 20','Dark in IR'))
start('film',140);head(16,'A separate absorber above a readout circuit')
for i,(h,colr,l) in enumerate([(45,L,'Light-sensitive film'),(77,Y,'Electrical contacts'),(110,W,'Silicon readout')]):
    if i==1:
        for x in range(18,403,49):box(x,h-11,43,22,colr)
    else:box(18,h-11,386,22,colr)
    tag(211,h,l,153,19,colr)
for x in [45,95,333,377]:
    arr(x,25,x,53,B);arr(x,56,x,105,T)
end()
tracks('nightwalk','Combining a short burst',[('Camera',[(i,i+.8,T) for i in range(6)]),('Window',[(i,i+.8,B) for i in range(6)]),('Moving face',[(2,2.8,R)])],6)
tracks('finishline','Which frame includes the event?',[('Airborne',[(2.4,3.5,R)]),('Slow burst',[(i,i+.32,B) for i in [0,4,8]]),('Fast burst',[(i,i+.32,T) for i in range(9)])],9)
start('turncloth',147);head(17,'A change of direction','Fixed sensor grid')
for j in range(2):
    for i in range(14):
        for v in range(7):
            ph=2*pi*.46*(i*cos(j*pi/4)+v*sin(j*pi/4))
            box(17+j*201+i*13,34+v*13,12,12,gray(.5+.44*cos(ph)))
    txt(107+201*j,135,['Across the rows','Turned 45 degrees'][j],G,10.6)
end()

# Three tests of information lost during readout.
start('clipping',157)
head(16,'Which device runs out first?','Same input along a row')
for j,(l,v,hi,lo) in enumerate([('Jacket','20','20','20'),('Curtain','5,000','Clips','5,000'),('Window','30,000','FD full','FD full')]):
    y=65+j*34;txt(78,y,l,G,11,'right')
    for i,s in enumerate([v,hi,lo]):
        tag(138+i*105,y,s,97,28,W if i==0 else (L if s==v else Y))
for j,l in enumerate(['Input','8× path','1× path']):txt(138+j*105,39,l,D,10.8,weight=1)
end()
start('lostreset',153);head(16,'At the end of a bright exposure','Electrons')
for j,values in enumerate([[7000,1000,34000],[7000,0,0]]):
    y=64+j*49;txt(96,y,['Before reset','After reset'][j],G,11,'right')
    for i,v in enumerate(values):
        x=151+i*99;tag(x,y,format(v,','),88,29,L if v else Y)
        if i==0:line(x+45,y,x+54,y,G,.9,True)
        if i>0 and j:txt(x,88,'×',R,14,weight=1)
for i,l in enumerate(['Diode','FD','Extra store']):txt(151+i*99,38,l,D,11,weight=1)
txt(260,140,'35,000 electrons lost',R,10.8,weight=1);end()
start('refs',174);head(16,'What does the column remember?','Before transfer')
for j in range(2):
    x=16+j*205;txt(x+91,40,['One shared reference','Local references'][j],D,11,weight=1)
    for i,v in enumerate([996,1002,998]):
        y=70+i*34;tag(x+33,y,'Row '+str(i+1),60,25,W)
        if j or i==2:
            arr(x+65,y,x+88,y,B)
            tag(x+135,y,str(v)+' mV',90,26,L)
        else:
            txt(x+135,y,str(v)+' mV',G,10)
            line(x+102,y,x+170,y,R,1.4)
    txt(x+91,162,['Last reset only','All three preserved'][j],T,10.5)
end()

# Chapter 33. The sample counts, time windows and workloads are teaching
# examples. Reported numbers are identified separately in the captions.
start('hdr30-finish',149)
for j,title in enumerate(('Rows finish in turn','All rows finish together')):
    x=12+204*j
    box(x,9,192,130,W,None,5)
    txt(x+96,26,title,T,11,weight=1)
    line(x+117,42,x+117,117,D,2)
    txt(x+117,128,'Finish line',D,10)
    arr(x+25,47,x+91,47,B,1.5)
    pts=[(x+100+(i-1)*(0 if j else 28),65+i*21) for i in range(3)]
    path(pts,R,4)
    for i,(a,b) in enumerate(pts):
        line(x+25,b,x+180,b,G,.5,True)
        dot(a,b,R,5)
        txt(x+12,b,'ABC'[i],D,10,'left',1)
end()
start('hdr30-left',126)
head(17,'Just before the shutter closes','Electrons')
for x,s in [(166,'Still in diode'),(318,'Already in overflow')]:txt(x,42,s,D,11,weight=1)
for y,desc,n,m in [(68,'Cap shade',20,0),(101,'White vest',4000,38000)]:
    txt(15,y,desc,D,11,'left')
    tag(166,y,f'{n:,}',118,26,L,T)
    tag(318,y,f'{m:,}',153,26,Y if m else W,R if m else G)
end()
start('hdr30-map',215)
head(17,'One pixel in the Sony / Tohoku design','Charge paths')
for x,a,b,bg in [(59,'PD','Photodiode',W),(210,'PST','Pinned store',L),(361,'LOFIC','Capacitor',Y)]:
    box(x-46,72,92,47,bg,None,4)
    txt(x,86,a,D,12,weight=1);txt(x,104,b,G,10.5)
for x,t in [(134,'TRG'),(285,'CPG')]:
    arr(x-27,96,x+27,96);txt(x,81,t,R,10.5,weight=1)
txt(59,44,'Light',B,11,weight=1)
arr(59,54,59,70,B)
tag(210,49,'STG controls depth',138,25,D,W)
line(210,62,210,72,D,2)
for x,a,b in [(59,'OFG','Drain'),(210,'FDG','FD   ·   Sense node')]:
    arr(x,120,x,160)
    txt(x+10,140,a,R,10.5,'left',1)
    tag(x,177,b,92 if x==59 else 148,32,W)
arr(286,177,311,177,T)
tag(362,177,'Amplifier',94,32,D,W)
end()

def inventory30(key,title,rows):
    start(key,65+len(rows)*35)
    head(16,title,'Electrons')
    for x,lab in [(55,'Stage'),(154,'Diode'),(254,'Pocket'),(354,'Capacitor')]:
        txt(x,42,lab,D,11,weight=1)
    for i,(desc,*nums) in enumerate(rows):
        y=69+i*35
        txt(55,y,desc,D,10.8,weight=1,width=92)
        for j,(n,limit) in enumerate(zip(nums,(4000,6000,40000))):
            x=154+100*j
            box(x-45,y-13,90,26,W,None,2)
            if n:box(x-45,y-13,90*n/limit,26,(L,L,Y)[j])
            txt(x,y,f'{n:,}',D,11.4,weight=1)
    end()
inventory30('hdr30-fill','As the vest supplies more electrons',[
    ('3,000 in',3000,0,0),('7,000 in',4000,3000,0),('42,000 in',4000,6000,32000)])
inventory30('hdr30-stop','All rows transfer their last packet',[
    ('Before',4000,6000,32000),('After',0,6000,36000)])
start('hdr30-wait',148)
head(17,'One exposure, three read times','Time →')
for i,n in enumerate(('Top','Middle','Bottom')):
    y=48+28*i
    txt(75,y,n,D,11,'right')
    box(85,y-9,124,18,T)
    box(209,y-9,35+60*i,18,Y)
    box(244+60*i,y-9,36,18,B)
    txt(262+i*60,y,'Read',W,10)
line(209,28,209,121,D,1.8,True)
txt(147,132,'Exposure',T,11,weight=1)
txt(281,132,'Both held',R,11,weight=1)
end()
start('hdr30-read',175)
head(16,'Where is the signal now?','Electrons')
for x,title in [(203,'Under the cap'),(341,'On the vest')]:
    txt(x,43,title,D,11,weight=1)
for i,(label,a,b) in enumerate([('After shutter','20 in pocket','6,000 in pocket'),('First reading','20 on FD','6,000 on FD'),('Still separate','0 in capacitor','36,000 in capacitor'),('Nodes joined','20 total','42,000 total')]):
    y=68+28*i
    txt(13,y,label,D,10.8,'left',width=116)
    for x,s in [(203,a),(341,b)]:
        tag(x,y,s,132,24,[W,L,Y,D][i],D if i<3 else W)
end()
start('hdr30-order',157)
head(16,'Two differences, opposite sample order','Time →')
for y,label,items in [(53,'CDS',('FD reset','Reference','Transfer','Signal')),
                      (115,'DRS',('Joined','Signal','Both reset','Reference'))]:
    txt(12,y,label,D,11,'left',1)
    for i,s in enumerate(items):
        x=91+91*i
        tag(x,y,s,78,29,(Y if s=='Reference' else L) if i%2 else W)
        if i:arr(x-51,y,x-40,y,D,1.3)
    line(182,y+16,182,y+24,G,1)
    line(182,y+24,364,y+24,G,1)
    line(364,y+24,364,y+16,G,1)
    dot(273,y+24,T,3)
end()

def time30(y,label,segs,mid=None):
    txt(99,y,label,D,10.8,'right',width=91)
    line(111,y,399,y,G,.7)
    for a,b,co in segs:box(111+36*a,y-7,(b-a)*36,14,co)
    if mid is not None:
        dot(111+36*mid,y,W,5)
        dot(111+36*mid,y,D,3.6)

def ticks30(y):
    for n in range(9):
        x=111+n*36
        line(x,y-12,x,y-7,G,1)
        txt(x,y+3,str(n),G,10)
start('hdr30-slots',172)
head(16,'When does each channel accept light?','Time in ms')
for i,(label,intervals,mid) in enumerate([('Full',[(0,8,T)],4),('Early',[(0,2,R)],1),('Centered',[(3,5,R)],4),('Split',[(.5,1.5,R),(6.5,7.5,R)],4)]):
    time30(44+27*i,label,intervals,mid)
ticks30(152)
end()
start('hdr30-streak',175)
head(16,'Image of a moving button','Position in pixels')
for i,(label,ranges) in enumerate([('Full',[(0,8)]),('Centered',[(3,5)]),('Split',[(.5,1.5),(6.5,7.5)])]):
    y=50+36*i
    txt(99,y,label,D,11,'right')
    box(103,y-15,304,30,D,None,3)
    for a,b in ranges:
        box(111+36*a,y-6,36*(b-a),12,L if i==0 else Y,None,5)
    line(255,y-15,255,y+15,W,1,True)
ticks30(157)
end()
start('hdr30-canon',160)
head(16,'Two memories in series','One path')
for i,label in enumerate(['Exposure memory','Readout memory']):
    txt(147+138*i,44,label,D,11,weight=1)
for i,(first,second) in enumerate([('Packet A','Free'),('Packet B','Packet A')]):
    y=75+i*54
    for x,s,w in [(39,'PD',48),(147,first,111),(285,second,111),(382,'FD',48)]:
        tag(x,y,s,w,29,L if s=='Packet A' else Y if s=='Packet B' else W)
    for x,a in [(65,89),(205,227),(343,356)]:arr(x,y,a,y,G,1.4)
arr(154,91,275,112,T,2)
end()


start('hdr30-ranges',209)
head(16,'Same charge, different voltage scales','Model')
for i,(s,lab,co) in enumerate([(1.9,'High gain',T),(0.94,'Middle gain',B),(.44,'Low gain',R)]):
    y=74+49*i
    txt(95,y-19,lab,co,11,'right',1)
    line(108,y,396,y,G,1);line(108,y-42,108,y,G,1)
    line(108,y-38,396,y-38,G,.7,True)
    x=108+288*min(1,1/s)
    path([(108,y),(x,y-38*min(s,1)),(396,y-38*min(s,1))],co,2.1)
    dot(324,y-38*min(.75*s,1),co,4)
line(324,27,324,180,D,1.1,True)
txt(108,192,'More collected charge →',G,10.8,'left')
txt(324,192,'Same input',D,10.8,weight=1)
end()
start('hdr30-work',190)
head(16,'Work needed for twelve pixels','Time →')
for i,(n,k,s,co) in enumerate([(4,1,'One reading',T),(4,3,'Three readings',B),(12,3,'Three readings',R)]):
    x=81+131*i
    txt(x,43,s,D,11,weight=1)
    txt(x,62,str(n)+' paths',G,11)
    grid(x-54,78,12*k//n,n,8,lambda a,b:co)
    txt(x+22,95,str(12*k//n)+' ticks',co,10.6,'left',1)
    if i<2:line(x+65,33,x+65,173,L,1.5)
end()
start('hdr30-stack',181)
head(16,'Behind the light-sensitive layer','Cross section')
for x in range(30,401,30):arr(x,32,x,49,B,1.1)
box(15,51,390,29,T)
txt(210,65,'Sensor wafer',W,11,weight=1)
for i in range(3):
    x=15+i*135
    box(x,91,120,39,D)
    txt(x+60,110,'Logic '+str(i+1),W,11,weight=1)
    for j in range(5):box(x+7+j*24,80,10,11,R)
    if i<2:box(x+120,91,15,39,Y)
arr(142,152,142,123,R)
txt(132,155,'Gap fill',R,11,'right',1)
arr(279,152,292,89,R)
txt(270,155,'Copper contacts',R,11,'right',1)
end()
start('hdr30-knee',237)
head(16,'Readings across the storage limit','Thousands of electrons')
for x,lab,co in [(20,'Small',T),(118,'Wide, all kept',R),(265,'Wide, 20% lost',B)]:
    line(x,44,x+18,44,co,2.5,co==B)
    txt(x+24,44,lab,co,10.7,'left',1)
def knee30(a,b):return 56+a*22,190-8*b
for n in range(0,16,3):
    x,y=knee30(n,n)
    line(x,70,x,190,L,.8);line(56,y,386,y,L,.8)
    txt(x,202,n,G,10)
    txt(44,y,n,G,10,'right')
line(56,70,56,190,D,1);line(56,190,386,190,D,1)
line(56,190,386,70,R,2.5)
line(56,190,188,142,T,2.2)
line(188,142,386,142,T,2.2)
line(188,142,386,84.4,B,2.2,True)
dot(188,142,D,3);txt(68,79,'Output',D,10.8,'left')
txt(220,223,'Collected charge',D,11,weight=1)
end()
start('hdr30-noise',119)
head(16,'Variance at 5,000 electrons','Approximate shares')
fraction=5000/(5000/10**(32.3/20))**2
box(15,40,390*fraction,36,T)
box(15+390*fraction,40,390*(1-fraction),36,B)
for x,label,s,co in [(81,'34%','Photon statistics',T),(276,'66%','Other contributions together',B)]:
    txt(x,58,label,W,12,weight=1);txt(x,95,s,co,11,weight=1)
end()
bars('hdr30-spread',[('Full 8 ms',sqrt(64/12),'2.31',T),('Centered',sqrt(4/12),'0.58',R),('Split',sqrt(9+1/12),'3.01',B)],3.1,'RMS pixels','At one pixel per millisecond')
start('hdr30-flash',173)
head(16,'Brief flashes and repeated sampling','Time in ms')
for i,(label,ranges) in enumerate([('Full',[(0,8,T)]),('Short',[(n+.375,n+.625,R) for n in range(8)]),('Pulse seen',[(3.43,3.57,B)]),('Pulse missed',[(3.93,4.07,B)])]):
    time30(43+i*26,label,ranges)
for n,y in [(3.5,95),(4,121)]:
    line(111+36*n,33,111+36*n,y,D,1.1,True)
ticks30(150)
end()
start('hdr30-volts',147)
head(16,'If the steepest scale never changed','Model')
for x,lab in [(85,'Electrons'),(210,'Gain per electron'),(341,'Voltage step')]:txt(x,43,lab,D,11,weight=1)
for i,(n,v) in enumerate([('10','3 mV'),('1,000','0.30 V'),('160,000','48 V')]):
    y=68+28*i
    for x,s in [(85,n),(210,'300 µV'),(341,v)]:
        tag(x,y,s,110,25,Y if i==2 else W,R if i==2 else D)
    txt(147,y,'×',D,12);txt(276,y,'=',D,12)
end()
bars('hdr30-seam',[('Before',1000,'1,000 nm',B),('After',200,'200 nm',T)],1000,'','Height variation at the bonding surface')
start('hdr30-speed',148)
head(16,'Fixed number of conversions','Milliseconds')
for i,(lab,n) in enumerate([('4 paths',6),('12 paths',2)]):
    y=56+40*i
    txt(88,y,lab,D,11,'right',1)
    box(99,y-15,30*n,30,T)
    txt(99+15*n,y,str(n)+' ms',W,11,weight=1)
    box(99+30*n,y-15,120,30,D)
    txt(159+30*n,y,'Other work',W,11,weight=1)
for n in range(0,11,2):
    x=99+n*30
    line(x,116,x,121,G,1)
    txt(x,132,n,G,10.5)
end()
start('hdr30-last',150)
head(16,'Three changes to the experiment','What to inspect')
for j,lab in enumerate(('Target in motion','Brighter light','Later flash')):
    x=78+132*j
    box(x-61,35,122,102,W,None,5);txt(x,51,lab,D,11,weight=1,width=116)
    if j==0:
        for k in range(4):
            line(x-28,68+10*k,x+28,68+10*k,L,6)
            dot(x-8+5*k,68+10*k,T,4)
        arr(x+11,83,x+38,83,R)
    elif j==1:
        for k in range(8):
            box(x-47+k*12,69,11,29,'#'+('%02x'%(40+28*k))*3)
        line(x+12,65,x+12,103,R,2)
    else:
        for k in range(3):
            y=73+k*12
            line(x-42,y,x+42,y,G,1);box(x-28+k*25,y-8,6,8,T)
        line(x,61,x,104,R,1.5,True)
    txt(x,119,['Row alignment','Noise at the join','Light during hold'][j],T,10.5,weight=1,width=116)
end()


# Keep the geometry fixed while the active connections change. Solid arrows
# mark charge paths. A dashed line shows voltage sensing at the input gate.
def state30(key,rows):
    start(key,14+len(rows)*126)
    for j,(title,sub,mode,counts) in enumerate(rows):
        y=15+126*j
        head(y,title,sub)
        for x,dy,n,bg in [(59,40,0,W),(202,40,1,L),(350,40,2,Y),(202,90,3,W)]:
            box(x-52,y+dy-18,104,36,bg,None,3)
            txt(x,y+dy-7,('Photodiode','Pocket','Capacitor','Sense node')[n],D,10.2,weight=1)
            txt(x,y+dy+8,counts[n],D,10.3)
        if mode=='push':
            arr(112,y+40,149,y+40,T,2.4);arr(255,y+40,297,y+40,T,2.4)
        else:
            switch(130,y+40,False)
            if mode=='wide':
                line(254,y+40,298,y+40,T,2.6);dot(276,y+40,T,3)
            elif mode=='hold':
                arr(256,y+40,296,y+40,R,1.2,True)
            else:switch(276,y+40,False)
        if mode in ('push','hold'):
            line(202,y+58,202,y+62,D,1.1);line(202,y+70,202,y+72,D,1.1)
            line(194,y+66,210,y+66,R,2.5)
        elif mode=='small':arr(202,y+58,202,y+72,T,2)
        else:line(202,y+58,202,y+72,T,2.6)
        tag(350,y+90,'Amplifier',104,26,D,W)
        if mode in ('small','wide'):
            line(254,y+90,297,y+90,B,1.6,True)
        else:line(254,y+90,297,y+90,G,.75,True)
        if mode=='hold':
            arr(59,y+58,59,y+76,G)
            tag(59,y+90,'Drain',80,25,W)
        if j<len(rows)-1:line(14,y+109,406,y+109,L,.9)
    end()
state30('hdr30-isolate',[
    ('1   The last packet leaves the diode','End of exposure','push',('4,000 leave','Full','4,000 enter','Isolated')),
    ('2   The two signals wait in storage','Waiting for row','hold',('New arrivals','6,000 held','36,000 held','Isolated'))])
state30('hdr30-route',[
    ('1   The pocket empties into FD','Small reading','small',('Isolated','6,000 leave','36,000 held','6,000 arrive')),
    ('2   The two regions are joined','Wide reading','wide',('Isolated','Bridge','Connected','Connected'))])

# Part III. Illustrative exposures in the concert hall, not measured camera data.
start('p3-scene',165)
for x,label in [(74,'Dark stripes'),(210,'Bright sign'),(346,'Moving hand')]:
    box(x-61,12,122,105,W,None,5)
    txt(x,133,label,T,11,weight=1)
for k in range(9):
    path([(24+11*k,27),(29+11*k,60),(24+11*k,101)],D if k%2 else G,10)
box(162,26,96,77,Y)
for x in [167,222]:box(x,31,31,67,W)
txt(210,64,'CAFE',D,26,weight=1)
for i in range(7):
    box(294+i*15,41,14,60,W,D,1)
    if i in [0,1,3,4,5]:box(304+i*15,41,9,33,D)
for i in range(3):
    x=306+22*i
    line(x,25,x+7,69,[L,'#65B5AE',T][i],10)
    dot(x+7,69,[L,'#65B5AE',T][i],5)
arr(310,29,383,29,R)
for x,s in zip([74,210,346],['Noise','Clipping','Timing']):txt(x,151,s,G,10.5)
end()

start('p3-limit',175)
head(16,'Two patches of the sign','Electrons')
for j,n in enumerate([24000,32000,12000,16000]):
    y=56+j*25+(5 if j>=2 else 0)
    txt(90,y,['6 ms   A','6 ms   B','3 ms   A','3 ms   B'][j],D,11,'right')
    box(100,y-8,256,16,W)
    box(100,y-8,.008*min(n,20000),16,T)
    if n>20000:box(260,y-8,.008*(n-20000),16,Y)
    txt(406,y,f'{min(n,20000):,}',D,11,'right',1)
line(260,41,260,149,R,1.5,True)
txt(260,33,'Well fills',R,10,weight=1);txt(406,33,'Kept',D,10,'right',1)
for i in [0,8,16,24,32]:txt(100+8*i,160,f'{i:,}k' if i else '0',G,10)
end()

start('p3-shadows',168)
head(16,'How far apart are the stripes?','Electrons')
for i,n in enumerate([16,24,8,12]):
    y=43+i*23+(6 if i>=2 else 0)
    txt(104,y,('6 ms' if i<2 else '3 ms')+('   dark' if i%2==0 else '   light'),D,10.5,'right')
    x=122+8.7*n
    co=T if i%2==0 else B
    d=8.7*sqrt(n+9)
    line(x-d,y,x+d,y,co,2)
    for e in (x-d,x+d):line(e,y-5,e,y+5,co,1.5)
    dot(x,y,co,4)
    txt(x+d+9,y,n,co,10.5,'left',1)
line(122,138,400,138,G,.8)
for i in range(0,33,4):
    x=122+i*8.7;line(x,138,x,142,G,1);txt(x,153,i,G,10)
end()

steps('p3-bottleneck',('A   The diode fills while light is arriving','32,000 arrive','20,000 held','20,000 read'),
      ('B   The diode holds everything but the meter clips','32,000 arrive','32,000 held','20,000 read'))
start('p3-meter',169)
head(16,'One volt from zero to full scale','Step for 16 electrons')
for j,(label,cap,signal) in enumerate([('50 µV per electron','20,000 electrons','800 µV'),('25 µV per electron','40,000 electrons','400 µV')]):
    y=50+65*j
    txt(15,y-10,label,D,11,'left',1)
    box(15,y+3,244,9,T if j==0 else B)
    for i in range(5):line(15+61*i,y+12,15+61*i,y+17,D,1)
    txt(15,y+28,'0',G,10,'left');txt(259,y+28,cap,G,10.5,'right')
    tag(338,y+6,signal,102,32,W,T if j==0 else B)
end()
start('p3-score',160)
head(16,'Three milliseconds of light in each row','Time in ms')
for i,s in enumerate(['Top','Middle','Bottom']):
    y=43+i*31
    txt(76,y,s,D,11,'right')
    line(88,y,398,y,G,.7)
    box(88+124*i,y-9,46.5,18,T)
    txt(111+124*i,y,'3 ms',W,10)
for j in [0,4,8,12,16,20]:
    x=88+j*15.5
    line(x,120,x,126,G,1);txt(x,141,j,G,10.2)
end()

start('p3-quarter',166)
head(16,'One patch of cloth','Mean photoelectrons')
for x,s in [(100,'24 megapixels'),(320,'96 megapixels')]:
    txt(x,44,s,D,11,weight=1)
    box(x-45,59,90,90,L,T)
txt(100,104,'16',T,22,weight=1)
line(320,59,320,149,T,1.4);line(275,104,365,104,T,1.4)
for x in (298,342):
    for y in (82,127):txt(x,y,'4',T,15,weight=1)
arr(160,104,260,104,R)
txt(210,88,'Same area',R,10.5,weight=1)
end()
steps('p3-bin',('Sum of four separate readings','4 packets','4 readings','6 e⁻ noise'),
      ('One reading of the combined charge','4 packets','1 reading','3 e⁻ noise'))
bars('p3-queue',[('24 MP',16,'16 ms',T),('96 MP',32,'32 ms',R),('96 MP, faster',16,'16 ms',B)],32,'Full scan','Four, four and two µs per row')


# Distinguish the area occupied by additional logic from the vertical
# partition inside a single pixel. Blue shows the extra logic only.
start('stack-regions',191)
head(16,'Looking through the imaging area','Conceptual plan views')
for j,(model,desc) in enumerate([('Nikon Z6','Conventional BSI'),('Nikon Z6III','Partial stack'),('Nikon Z8','Full stack')]):
    x=12+134*j
    txt(x+64,43,model,D,12,weight=1)
    box(x,61,128,85,L,T)
    if j==1:
        for y in [55,135]:box(x,y,128,17,B)
    if j==2:box(x,61,128,85,B)
    for i in range(1,8):line(x+16*i,62,x+16*i,145,W,.55)
    for k in range(1,5):line(x+1,61+17*k,x+127,61+17*k,W,.55)
    txt(x+64,172,desc,T,11,weight=1,width=127)
end()
bars('stack-times',[('Z6    24.5 MP',50.8,'50.8 ms',R),('Z6III    24.5 MP',14.4,'14.4 ms',B),('Z8    45.7 MP',3.7,'3.7 ms',T)],51,'Electronic shutter','Largest RAW stills')
start('stack-lean',204)
head(16,'One frame width per second','Crops at equal scale')
for j,(model,delay,co) in enumerate([('Z6',50.8,R),('Z6III',14.4,B),('Z8',3.7,T)]):
    x=12+134*j
    txt(x+64,42,model,co,11.5,weight=1)
    box(x,57,128,109,W,None,3)
    for k in range(0,6):line(x+22+16*k,60,x+22+16*k,162,L,.9)
    line(x+22,61,x+22,162,G,1,True)
    line(x+22,61,x+22+1.6*delay,162,co,4)
    txt(x+64,184,f'{delay:.1f} pixels',co,11,weight=1)
end()
start('stack-pixel',221)
head(16,'Inside one pixel','Same footprint')
for j,lab in enumerate(['Conventional stack','Two-layer transistor pixel']):
    x=14+j*200
    txt(x+96,44,lab,D,11.3,weight=1,width=190)
    for k in range(4):arr(x+24+47*k,55,x+24+47*k,74,B)
    box(x,77,192,38,L)
    txt(x+(51 if j==0 else 79),96,'Photodiode',T,11,weight=1)
    tx=x+(102 if j==0 else 158)
    box(tx,77,30 if j==0 else 34,38,D)
    txt(tx+(15 if j==0 else 17),96,'TX',W,10.5,weight=1)
    if j==0:
        box(x+132,77,60,38,Y);txt(x+162,90,'Other',R,10,weight=1);txt(x+162,103,'devices',R,10,weight=1)
        txt(x+96,146,'Share one plane',G,11)
    else:
        line(tx+17,115,tx+17,130,T,2)
        box(x,130,192,32,Y)
        txt(x+96,146,'Reset, amplifier, select',R,11,weight=1)
    box(x,177,192,30,B);txt(x+96,192,'System logic',W,11,weight=1)
end()

# Design 1 is a choice. Designs 2 and 3 preserve a pair.
start('iso-choice',220)
head(16,'Dual base ISO','One base selected')
for y,s in [(48,'Low base'),(84,'High base')]:tag(69,y,s,111,27,L if y==84 else W)
arr(127,84,171,67,T)
tag(220,66,'Exposure',94,29,W)
arr(270,66,297,66,T);tag(353,66,'One setting',108,29,L)
line(14,109,406,109,G,.65)
head(127,'Dual Gain Output','Both signals retained')
tag(67,173,'One exposure',113,31,W)
for y,s in [(156,'Low gain'),(192,'High gain')]:
    arr(125,173,163,y,T);tag(217,y,s,104,28,L)
    arr(271,y,304,173,T)
tag(356,173,'Merged',100,31,D,W)
end()
start('iso-takes',149)
head(16,'Lumix S1H in V-Log','Two takes')
for x,s,co in [(95,'Base 640',B),(325,'Base 4000',T)]:
    txt(x,45,s,co,11,weight=1)
    box(x-79,61,158,47,co,None,3)
    txt(x,84,'Jacket and window',W,11,weight=1)
box(176,61,68,47,'#DDE4E7')
txt(210,84,'Pause',G,10)
arr(16,127,404,127,D,1.1)
end()
start('iso-both',165)
head(16,'Both scales at each site','Teaching example')
for x,t in [(63,'Signal'),(168,'High gain'),(266,'Low gain'),(362,'Use')]:
    txt(x,46,t,D,11,weight=1)
for j,(s,h,l,which) in enumerate([('Dark fold','Clear','Too faint','High'),('Window','Clipped','Clear','Low')]):
    y=80+43*j
    tag(63,y,s,98,34,W)
    tag(168,y,h,90,34,Y if j else L)
    tag(266,y,l,90,34,L if j else W)
    tag(362,y,which,82,34,T,W)
end()
start('iso-histories',220)
head(16,'Which light supplied the readings?','Time →')
for j,desc in enumerate(['Two frames','Two rows','One packet']):
    y=58+j*60
    txt(12,y,desc,D,11,'left',1)
    for k in range(2):
        cy=y+(k-.5)*21
        txt(156,cy,'Low' if not k else 'High',D,10,'right')
        box(168,cy-8,238,16,W)
        x=168+(124*k if j==0 else 0)
        box(x,cy-8,114,16,B if not k else T)
        txt(x+57,cy,'Row B' if k and j==1 else 'Row A',W,10)
    if j<2:line(14,y+30,406,y+30,L,1.3)
end()
start('iso-keep',192)
head(17,'How many scales describe each site?')
for j,(label,action,n) in enumerate([('S1H','Selected base','One'),('Canon C70','DGO mode','Two'),('Takayanagi','Figure 10 in the paper','Two'),('Sony L910','TCG-HDR mode','Three')]):
    y=50+j*39
    txt(14,y,label,D,11,'left',1)
    tag(188,y,action,163,29,W)
    arr(275,y,297,y,G)
    tag(353,y,n+' scale'+('s' if j else ''),101,29,L if j else Y)
end()

# LYTIA. Diagrams show published modes and hypothetical illumination.
start('ly-road',185)
head(16,'When does the cyclist pass the sign?','Scene in motion')
for j,(x,label) in enumerate([(20,'During the exposure'),(226,'A later observation')]):
    box(x,33,174,96,W,None,2)
    box(x+42,48,90,30,Y)
    txt(x+87,63,'CAFE',R,15,weight=1)
    line(x+6,122,x+168,122,G,1)
    z=x+55+59*j
    for a in [-20,20]:
        c.setLineWidth(2);c.setStrokeColor(col(T));c.circle(z+a,H-108,13,fill=0,stroke=1)
    path([(z-20,108),(z-8,90),(z+17,90),(z,108),(z-20,108)],T,1.8)
    path([(z,108),(z-8,90),(z+3,75),(z+19,88),(z+20,108)],D,3)
    dot(z+5,66,D,6)
    txt(x+87,143,label,D,10.7,weight=1)
arr(32,165,387,165,B,1.2)
end()
start('ly-triple',178)
head(16,'Three scales share one exposure','Illustrative ranges')
txt(14,47,'Storage',D,11,'left',1)
box(117,36,118,22,L);box(235,36,166,22,Y)
txt(176,47,'Diode',T,11,weight=1);txt(318,47,'Added capacity',R,11,weight=1)
for i,(a,b,lab,co) in enumerate([(117,240,'High gain',T),(190,322,'Middle gain',B),(271,401,'Low gain',R)]):
    y=82+25*i
    txt(103,y,lab,D,11,'right')
    box(117,y-6,284,12,W)
    box(a,y-6,b-a,12,co)
txt(117,158,'Shadow',G,10.5,'left');txt(401,158,'Highlight',G,10.5,'right')
arr(173,158,332,158,G,1.2)
end()
start('ly-crop',190)
head(16,'The central quarter of the image','Geometric crop')
for j,(x,model,count) in enumerate([(110,'901    ·    200 MP','50 MP'),(310,'L910    ·    50 MP','12.5 MP')]):
    txt(x,42,model,D,11,weight=1)
    n=32 if j==0 else 16
    grid(x-72,56,n,3*n//4,144/n,lambda a,b:T if n/4<=a<.75*n and n*3/16<=b<n*9/16 else L)
    txt(x,177,count,T,11,weight=1)
end()

start('ly-area',212)
head(16,'Same scale in both comparisons','Widths in µm')
for j,(x,pitch,n,label) in enumerate([(54,1.22,1,'L910'),(129,.70,1,'901'),(232,1.22,2,'L910'),(350,.70,4,'901')]):
    a=34*pitch
    y=150-n*a
    txt(x,42,label,D,11,weight=1)
    grid(x-n*a/2,y,n,n,a,lambda u,v:T if not j%2 else B)
    txt(x,165,f'{pitch*n:.2f}',D,11,weight=1)
line(168,35,168,198,G,.8,True)
txt(91,190,'One site',G,11)
txt(291,190,'One output group',G,11)
end()

start('ly-clock',195)
head(16,'Which integrations contribute?','Time →')
for j,(lab,output) in enumerate([('L910','3 gains + LOFIC'),('901','2 gains'),('901 hybrid','2 gains + short')]):
    y=55+44*j
    txt(83,y,lab,D,10.6,'right',1)
    line(91,y,281,y,G,1)
    box(96,y-9,131,18,T)
    txt(161,y,'One integration',W,10.3,weight=1)
    if j==2:box(244,y-9,23,18,T)
    tag(347,y,output,122,31,W)
txt(95,174,'The short sample adds another interval.',G,10.8,'left')
end()
start('ly-edge',171)
head(16,'What one site sees as the cyclist passes','Time in ms')
for y,label in [(47,'Subject'),(78,'Long'),(107,'Early short'),(134,'Late short')]:
    txt(103,y,label,D,10.8,'right')
    line(116,y,396,y,G,.7)
box(116,36,245,22,D);txt(239,47,'Sleeve',W,10.6,weight=1)
box(361,36,35,22,Y);txt(378,47,'Sign',R,10.5,weight=1)
box(116,71,280,14,T);box(116,100,17.5,14,B);box(378.5,127,17.5,14,R)
line(361,59,361,145,R,.8,True)
for i in (0,1,2,3,4,5,6,7,8):txt(116+35*i,155,i,G,10.2)
end()

# Global shutter examples. Keep exposure duration and scan delay distinct.
start('gs-stripe',203)
head(16,'Moving stripe','Same speed, three shutters')
for j,(x,label,sub,dx,spread) in enumerate([(76,'Rolling','Short exposure',30,5),(210,'Global','Short exposure',0,5),(344,'Global','Long exposure',0,44)]):
    txt(x,47,label,D,11.7,weight=1)
    box(x-60,65,120,98,W)
    for k in range(94):
        off=dx*(k/93-.5)
        line(x+off-spread/2,67+k,x+off+spread/2,67+k,T if j<2 else '#81B9B8',1.2)
    txt(x,181,sub,G,10.6,weight=1,width=128)
end()

start('gs-nikon',201)
head(16,'Top, middle and bottom rows','Time in ms')
for i,desc in enumerate(['Z8 example','Alpha 9 III']):
    y=67+76*i
    txt(110,y,desc,D,11,'right',1)
    for j in range(3):
        z=y+19*(j-1)
        line(120,z,400,z,G,.6)
        box(120+70*(1.85*j if not i else 1.85),z-6,17.5,12,T)
line(14,105,406,105,L,1.2)
for i in range(5):txt(120+i*70,184,i,G,10.5)
end()

start('gs-flash',193)
head(16,'A uniform wall','Photograph')
for j,desc in enumerate(['Rolling','Global']):
    y=68+77*j
    txt(79,y,desc,D,11,'right',1)
    for i in range(3):
        z=y+20*(i-1)
        line(95,z,305,z,G,.65)
        box(108+(i if j==0 else 1)*71,z-7,44,14,T)
        box(326,z-10,76,20,Y if i==1 or j else D)
    box(198,y-33,6,66,R)
txt(207,16,'Flash',R,10.8,weight=1)
end()
start('gs-duration',176)
head(16,'Which part of the pulse is recorded?','Time in ms')
for i,s in enumerate(['Flash','1/4000 s','1/8000 s']):
    y=49+i*36
    txt(98,y,s,D,11,'right',1)
    line(110,y,404,y,G,.7)
    width=256/(2**i)
    box(258-width/2,y-8,width,16,R if not i else T)
for x,s in [(130,'0'),(194,'0.125'),(258,'0.25'),(322,'0.375'),(386,'0.5')]:
    line(x,62,x,142,G,.5,True)
    txt(x,155,s,G,10.6)
end()
start('gs-burst',153)
head(16,'A burst at 120 frames per second','1/4000 s')
for j in range(3):
    box(31+170*j,64,5.1,42,T)
line(31,84,382,84,T,.6)
arr(119,49,31,49,B,1.2);arr(116,49,201,49,B,1.2)
txt(116,37,'8.33 ms',B,11,weight=1)
dot(140,84,R,5)
txt(140,120,'Contact in the gap',R,11,weight=1)
arr(307,40,374,61,B,1.3);txt(300,39,'0.25 ms',B,11,'right',1)
end()

# Photographic measurements in Chapter 18. Draw all comparisons at equal scale.
from labs.hdr_room import scene, simulate, display, tone
from reportlab.lib.utils import ImageReader
from PIL import Image
def radiance_panel(a,x,y,w):
    u=np.rint(display(a)*255).astype('uint8')
    h=w*u.shape[0]/u.shape[1]
    c.drawImage(ImageReader(Image.fromarray(u)),x,H-y-h,w,h)
def pair(key,topic,left,right,u,v):
    h=194*u.shape[0]/u.shape[1]
    start(key,round(h+63))
    head(16,topic)
    for j,(a,s) in enumerate(((u,left),(v,right))):
        x=12+j*202
        radiance_panel(a,x,31,194)
        txt(x+97,h+46,s,D,10.6,weight=1,width=192)
    end()
hotel=scene()
capture=simulate(hotel)
lo,sh,full,merged=(capture[k] for k in ('long','short','extended','bracket'))
start('room-bracket',372)
for j,(pic,s) in enumerate([(lo,'A     1/125 s'),(sh,'B     1/2000 s')]):
    head(15+184*j,s,'f/4     ISO 100')
    radiance_panel(pic,59,29+184*j,302)
end()
curtain=np.s_[26:157,149:351]
desk=np.s_[151:225,2:118]
pair('room-black','Opening up the shadows','A     1/125 s','B     1/2000 s, raised 4 EV',
    7*lo[desk],7*16*sh[desk])
pair('room-white','Pulling the highlights down 4 EV','Ordinary pixel','With overflow storage',
    lo[curtain]/16,full[curtain]/16)
pair('room-merge','One tone curve, two ways to capture the room','One exposure with overflow','Two exposures merged',
    tone(full),tone(merged))
start('room-map',281)
head(16,'One exposure with overflow','After tone mapping')
radiance_panel(tone(full),12,33,396)
for i,(x,y,s) in enumerate([(22,193,'Desk'),(142,193,'Chair'),(192,92,'Curtain')]):
    X=12+396*x/470
    y=33+y*396/470
    line(X,y,X,y-17,W,1.1)
    dot(X,y,W,3.6);dot(X,y,D,2.2)
    tag(X,y-24,str(i+1),19,16,D,W)
    txt(75+135*i,255,str(i+1)+'   '+s,D,10.5,weight=1)
    txt(75+135*i,270,['151','3,648','42,720'][i]+' e⁻',T,10.9,weight=1)
end()
start('room-curve',204)
head(16,'How a tone curve compresses highlights','Linear light')
for v in [0,.25,.5,.75,1]:
    y=163-124*v
    line(45,y,390,y,'#C0D2D5',.7)
    txt(38,y,str(v),G,10,'right')
for v in range(9):
    x=45+v*43
    txt(x,176,v,G,10)
    line(x,163,x,166,G,1)
for fun,color in [(lambda a:min(a,1),R),(lambda a:a/(1+a),T)]:
    path([(45+43*a,163-124*fun(a)) for a in np.linspace(0,8,401)],color,2)
txt(324,30,'Clip at white',R,10.3,weight=1)
txt(307,72,'Compress highlights',T,10.3,weight=1)
for v in [3648/7000,42720/7000]:
    dot(45+v*43,163-124*v/(1+v),D,3)
txt(210,193,'Signal relative to the 7,000-electron level',D,10.5)
end()


# Exposure comparisons. The labeled readouts give a common scale for each test.
def settings(key,title,labels,xpos,rows):
    start(key,56+len(rows)*28)
    head(15,title)
    for x,l in zip(xpos,labels):
        txt(x,38,l,G,10.3,weight=1)
    for i,row in enumerate(rows):
        box(9,51+28*i,402,24,W if i%2==0 else '#DCEBEC',r=3)
        for j,(x,cell) in enumerate(zip(xpos,row)):
            txt(x,63+28*i,cell,T if j==len(row)-1 else D,10.9,weight=j in (0,len(row)-1))
    end()
settings('ex-portrait','Three ways to brighten a portrait',
         ['50 mm','Lens','Shutter','ISO','Photons'],[56,139,223,295,370],
         [['Start','f/4','1/250','400','500'],['Slower','f/4','1/125','400','1,000'],
          ['Wider','f/2.8','1/250','400','1,000'],['Higher ISO','f/4','1/250','800','500']])
settings('ex-controls','One stop darker on the rear screen',
         ['Change','Aperture','Shutter','ISO','Light'],[61,147,225,295,366],
         [['Original','f/2.8','1/160','800','100%'],['Shutter','f/2.8','1/320','800','50%'],
          ['Aperture','f/4','1/160','800','50%'],['Auto ISO','f/2.8','1/160','400','100%']])
settings('ex-gym','Equal brightness in the final photograph',
         ['Frame','f/2.8','ISO','Edit','Electrons'],[50,130,211,288,367],
         [['A','1/125','800','0 EV','800'],['B','1/1000','6400','0 EV','100'],['C','1/1000','800','+3 EV','100']])
settings('ex-eyes','Two ways to stop down for the second eye',
         ['Aperture','Time','ISO','Light','Image blur'],[57,132,201,266,352],
         [['f/2','1/250','400','100%','1 pixel'],['f/2.8','1/250','800','50%','1 pixel'],['f/2.8','1/125','400','100%','2 pixels']])
start('ex-tele',162)
head(16,'Following a hand at two focal lengths','Displacement')
for j,s in enumerate(['85 mm   1/320','170 mm   1/320','170 mm   1/640']):
    y=62+j*37
    txt(112,y,s,D,10.8,'right')
    for x,n,k in [(131,[3,6,3][j],T),(268,[16,32,32][j],B)]:
        w=n*(10 if k==T else 3)
        box(x,y-6,w,12,k)
        txt(x+w+6,y,str(n)+' px',k,10,'left',1)
txt(184,37,'Blur in a row',T,10.4,weight=1)
txt(332,37,'Full-height lean',B,10.4,weight=1)
end()
start('ex-dark',181)
head(16,'Two subtractions at different timescales')
txt(12,42,'Pixel readout',T,10.8,'left',1)
for x,v in [(159,'Reset sample'),(269,'Transfer'),(366,'Signal sample')]:
    tag(x,42,v,92,25,W,D)
arr(207,42,221,42);arr(317,42,323,42)
txt(262,68,'Microseconds',G,10.4)
line(12,89,408,89,G,.6)
txt(14,110,'Dark frame',T,10.8,'left',1)
for i,s in enumerate(['Shutter open','Shutter closed']):
    x=112+i*150
    box(x,99,146,35,[T,D][i])
    txt(x+73,116,s,W,11,weight=1)
    txt(x+73,149,'30 seconds',G,10.4)
end()
start('ex-red',180)
head(16,'Did the red channel clip?','Relative to white')
for i,l in enumerate(['Red signal','Recorded RAW','Preview']):
    txt(70+140*i,39,l,G,10.6,weight=1)
for j,triplet in enumerate([('0.72     0.85','0.72     0.85','1.00     1.00'),('1.08     1.28','1.00     1.00','1.00     1.00')]):
    for i,p in enumerate(triplet):
        x=70+140*i
        tag(x,68+65*j,p,110,29,Y if p.startswith('1.00') else W,D)
        if i!=2:arr(x+58,68+65*j,x+81,68+65*j,G)
    txt(210,98+65*j,['Petal texture remains in the RAW file','The red samples have lost the texture'][j],T if j==0 else R,10.4,weight=1)
end()
start('ex-corner',159)
head(16,'One stop of corner shading','Mean ± 1 standard deviation')
for j,(label,v,std) in enumerate([('Center',8,sqrt(17)),('Corner',4,sqrt(13)),('Corrected corner',8,2*sqrt(13))]):
    x=lambda z:138+z*15.5
    y=43+j*34
    color=[T,B,R][j]
    txt(118,y,label,D,10.6,'right',1)
    line(x(v-std),y,x(v+std),y,color,1.7)
    for q in [v-std,v+std]:line(x(q),y-5,x(q),y+5,color)
    dot(x(v),y,color,4)
line(x(0),130,x(16),130,G,.7)
for n in [0,4,8,12,16]:txt(x(n),143,n,G,10)
end()
start('ex-chain',197)
head(16,'Where is the extra range coming from?')
for j,labels in enumerate([('One exposure','Diode + overflow'),('Two exposures','Long + short')]):
    y=48+40*j
    tag(75,y,labels[0],128,29)
    arr(141,y,161,y);tag(225,y,labels[1],126,29,L)
    arr(290,y,311,67,T)
tag(360,67,'Combine',91,31,D,W)
arr(360,87,360,118,T)
tag(360,135,'Edit',91,29,D,W)
for i,s in enumerate(['Print or SDR screen','HDR screen']):
    tag(96,126+i*42,s,168,29,W,T)
    arr(311,135,183,126+i*42)
end()
start('ex-fold',197)
head(16,'A bright curtain at 1/125 s','Electrons')
tag(77,61,'42,720 arrive',126,32)
arr(144,61,176,61)
for j,(v,k) in enumerate([(7000,T),(35720,B)]):
    x=179 if not j else 216
    box(x,46,v/200,28,k)
    txt(x+v/400,60,'A' if not j else 'B',W,10.5,weight=1)
txt(189,32,'Diode',T,10.3,weight=1);txt(302,32,'Overflow',B,10.3,weight=1)
for i,(s,v) in enumerate([('High gain     A','7,000'),('Low gain     A + B','42,720')]):
    y=107+i*35
    txt(157,y,s,D,10.8,'right',1)
    box(179,y-8,35,16,T)
    if i:box(214,y-8,178.6,16,B)
    txt(391 if i else 222,y+17 if i else y,v,D,10.4,'right' if i else 'left',1)
txt(210,182,'The combined reading preserves the highlight.',T,10.5,weight=1)
end()
start('ex-hdrout',185)
head(16,'One photograph, two output choices','Relative luminance')
for y in [55,123]:
    for i,v in enumerate(([.8,.95,1.] if y==55 else [1.,2.,4.])):
        x=133+84*i
        if y==55:txt(x+38,35,['Bedding','Curtain','Reflection'][i],G,10.3,weight=1)
        tag(x+38,y+13,str(v)+'×',74,28,L if v<=1 else Y,D)
    txt(113,y+13,'SDR' if y==55 else 'HDR',D,11.3,'right',1)
    for i,v in enumerate(([.8,.95,1.] if y==55 else [1.,2.,4.])):
        box(133+84*i,y+32,v*19,7,T if v<=1 else R)
line(17,109,401,109,G,.6)
txt(210,174,'1× is reference white.',G,10.2)
end()
start('ex-halo',172)
head(16,'A bright border created in the edit','Brightness in stops')
from scipy.ndimage import gaussian_filter1d
u=np.arange(320)
a=np.where(u<160,-2.,2.)
b=gaussian_filter1d(a,25)
for i,(v,color) in enumerate([(a*.5,T),(a-.5*b,R)]):
    path([(40+x*1.08,88-24*t) for x,t in zip(u,v)],color,1.9,False)
txt(91,133,'Dark street',G,10.1)
txt(315,41,'Bright glass',G,10.1)
line(32,153,55,153,T,2.2);txt(61,153,'Global contrast',T,10.6,'left',1)
line(203,153,226,153,R,2.2);txt(232,153,'Local contrast with halo',R,10.6,'left',1)
end()

# Photographic comparisons across the book. All times, levels and pitches are
# teaching examples. Keep these on the same units as labs 04, 05 and 06.
start("time-map",242)
head(16,"1/4000 second per row","Time in milliseconds")
for i in range(5):
    xx=147+55*i
    txt(xx,37,i,G,10)
    line(xx,46,xx,207,L,.8)
for i,(s,co) in enumerate([("Mechanical",R),("Rolling",B),("Global",T)]):
    y=70+54*i
    txt(12,y-6,s,co,11,'left',1)
    txt(12,y+8,["Moving slit","Electronic","Electronic"][i],G,10,'left')
    for j,label in enumerate(['Top','Mid','Last']):
        z=y+14*(j-1)
        txt(139,z,label,D,9.5,'right')
        line(147,z,400,z,G,.45)
        box(147+(110*j if i<2 else 0),z-3.5,55/4,7,co)
txt(210,222,'Each bar lasts 0.25 ms. Only the bottom set lines up.',D,10.8)
end()

start('wait-map',146)
head(16,'Common stop, sequential readout','Time increases to the right')
for y,label,delay in [(62,'Top',28),(97,'Bottom',133)]:
    txt(62,y,label,D,11,'right',1)
    for xx,ww,co,s in [(71,121,T,'Collect'),(192,delay,B,'' if delay<40 else 'Wait in storage'),(192+delay,70,R,'Read')]:
        box(xx,y-11,ww,22,co)
        txt(xx+ww/2,y,s,W,10.1,weight=1)
line(192,32,192,117,D,1,True)
txt(192,131,'Both signals leave the photodiodes here',D,10.7,weight=1)
end()

start('bus-split',194)
head(16,'One signal at a time','Two independent routes')
for xx,split in [(45,False),(267,True)]:
    line(xx+54,39,xx+54,143,G,1.5)
    if split:
        box(xx+50,86,8,10,F)
        arr(xx+54,72,xx+54,41,T)
        tag(xx+54,34,'Reader A',84,18,T,W)
    arr(xx+54,113,xx+54,147,B)
    tag(xx+54,156,'Reader B' if split else 'Reader',84,18,B,W)
    for i in range(4):
        y=54+i*24
        co=T if i==0 and split else B if i==2 else G
        box(xx-24,y-9,42,18,co if co!=G else W,None,2)
        txt(xx-3,y,'Site '+str(i+1),W if co!=G else G,10)
        line(xx+18,y,xx+26,y,co)
        line(xx+26,y,xx+46,y if co!=G else y-8,co)
        line(xx+46,y,xx+54,y,co)
        dot(xx+54,y,co,2.1)
    txt(xx+54,181,'Sites 1 and 3 together' if split else 'Site 3 selected',D,10.5,weight=1)
line(207,27,207,183,L,1)
end()

start("letter-test",169)
head(16,"Two sides of the same letter","Electron equivalents")
for j,(s,xx) in enumerate([("What survives",77),("Sensitive scale",222),("Wide scale",350)]):
    txt(xx,40,s,G,10.8,weight=1)
for i,(s,v) in enumerate([('All charge kept','24,000   32,000'),('Both wells full','20,000   20,000')]):
    y=69+48*i
    txt(77,y,s,D,11,weight=1)
    for j,(xx,co,t) in enumerate([(222,G,'5,000   5,000'),(350,T if not i else G,v)]):
        box(xx-60,y-16,120,32,co,None,4)
        txt(xx,y,t,W,10.6,weight=1)
txt(210,151,"The edge survives only in the green pair.",T,10.8,weight=1)
end()

start("letter-time",256)
head(15,"Electrons in thousands","Constant illumination")
a0=64
def sx(t):return a0+54*t
for a,top,label in [(114,20,"In the diode"),(211,12,"Sent to the drain")]:
    txt(66,a-top*3.1-11,label,D,10.7,'left',1)
    for v in [0,top]:
        txt(51,a-3.1*v,v,G,10,'right')
        line(a0,a-3.1*v,sx(6),a-3.1*v,G,.55)
    for t in [3.75,5]:
        line(sx(t),a-3.1*top-2,sx(t),a+3,G,.85,True)
    for rate,co in [(4,B),(32/6,R)]:
        points=[]
        for t in np.linspace(0,6,241):
            v=min(t*rate,20) if top==20 else max(t*rate-20,0)
            points.append((sx(t),a-3.1*v))
        path(points,co,2.0)
    for v in ([20] if top==20 else [4,12]):
        txt(394,a-3.1*v,v,D,10,'left',1)
for t in [0,1,2,3,3.75,5,6]:
    txt(sx(t),225,t,G,10)
txt(208,244,"Time in milliseconds",G,10.7,weight=1)
txt(112,67,"Brighter",R,10,weight=1)
txt(223,97,"Darker",B,10,weight=1)
end()

start('lace-drain',157)
head(16,'White lace at f/4','Electrons per site')
for i,(val,y) in enumerate([(24000,55),(30000,97)]):
    txt(84,y,f'{val:,}',D,11,'right',1)
    box(95,y-13,200,26,T)
    box(295,y-13,(val-20000)/100,26,R)
    txt(195,y,'20,000',W,11,weight=1)
    txt(295+(val-20000)/200,y,f'{val-20000:,}',W,10.4,weight=1)
line(295,29,295,117,D,1,True)
txt(195,133,'Kept',T,11,weight=1)
txt(345,133,'Drained',R,11,weight=1)
end()

start('cds-window',150)
head(15,'One subtraction per exposure','Millivolts')
for xx,s in [(73,'Before TX'),(229,'After TX'),(351,'Difference')]:
    txt(xx,40,s,G,10.5,weight=1)
for i,y in enumerate([67,121]):
    tag(73,y,['1,200.00','1,202.00'][i],91,27,W,D)
    tag(229,y,['1,161.75','1,163.75'][i],91,27,W,D)
    arr(118,y,182,y,T)
    tag(351,y,'38.25',79,27,T,W)
arr(116,75,186,113,R,1.3,True)
txt(239,93,'Wrong pair gives 36.25',R,10.3,'left',1)
end()

start('tile-raw',165)
head(16,'One Bayer tile','12-bit RAW example')
for i,(s,co) in enumerate([('R   825',R),('G   953',T),('G   942',T),('B   698',B)]):
    tag(58+91*(i%2),66+51*(i//2),s,86,46,co,W)
for i,(a,b) in enumerate([('White','4,000'),('Red site','825'),('Black','512')]):
    txt(230,51+27*i,a,G,11,'left')
    txt(397,51+27*i,b,D,11,'right',1)
line(231,121,397,121,G,1)
txt(314,139,'825 − 512 = 313 DN',T,11,weight=1)
end()

start('pupil-corner',180)
head(16,'A view from behind the lens','Simplified ray paths')
line(35,151,393,151,D,3)
line(45,48,156,48,D,5);line(264,48,384,48,D,5)
txt(210,37,'Exit pupil',D,10.7,weight=1)
for pos,co in [(210,T),(355,R)]:
    for k in [156,210,264]:
        line(k,48,pos,150,co,1.9 if k==210 else .85,k==210)
    dot(pos,150,co,4)
    txt(pos,167,'Center' if pos==210 else 'Corner',co,10.8,weight=1)
txt(54,135,"Sensor",D,10.5,'left')
end()

start('race-verdict',165)
head(15,'What can our design keep?')
for j,s in enumerate(['Interior mode','Race mode']):
    txt(236+114*j,41,s,D,10.5,weight=1)
for i,(s,vals) in enumerate([('Extra highlight capacity',['Yes','No']),('Common stop for diode',['No','Yes']),('Common stop for excess',['No','No store'])]):
    y=69+35*i
    txt(13,y,s,D,10.5,'left',1)
    for j,v in enumerate(vals):
        tag(236+114*j,y,v,102,28,L if v=='Yes' else Y,D)
end()

start('vest-scale',179)
head(14,'One repeat, viewed at two scales')
for i,(y,label,unit) in enumerate([(66,'Vest','1 mm'),(123,'Sensor','10 µm')]):
    txt(90,y,label,G,11,'right',1)
    for k in range(3):
        box(105+100*k,y-10,53,20,T if not i else B,None,3)
    arr(132,y-20,232,y-20,D,1);arr(232,y-20,132,y-20,D,1)
    tag(182,y-20,unit,53,17,F,D)
for i in range(10):
    box(101+i*30,138,28,10,L if i%2 else G)
txt(246,163,'One site every 3 µm',G,10.6)
end()

start('vest-contrast',179)
head(15,'From thread to sensor','One repeat in 10 µm')
for v in [80,100,120]:
    txt(39,89-(v-100)*2.35,v,G,10,'right')
    line(50,89-(v-100)*2.35,400,89-(v-100)*2.35,L,1)
for k,(val,s,co) in enumerate([(20,'Original',G),(9.16,'Lens',R),(7.36,'Pixel + motion',B),(5.82,'Mixing',T)]):
    path([(50+350*t,89-2.35*val*cos(2*pi*t))for t in np.linspace(0,1,240)],co,1.8)
    xx=[16,108,183,321][k]
    line(xx,161,xx+17,161,co,2.4)
    txt(xx+22,161,s,co,10,'left',1)
end()

start('vest-alias',186)
head(15,'Red sites every 6 µm','Distance on sensor')
for ii in range(6):
    xx=37+ii*69
    line(xx,39,xx,128,L,1.3)
    txt(xx,141,str(6*ii),G,10.1)
for period,co in [(10,T),(15,R)]:
    path([(37+11.5*t,81-37*cos(2*pi*t/period)) for t in np.linspace(0,30,401)],co,1.8)
for ii in range(6):
    dot(37+69*ii,81-37*cos(2*pi*6*ii/10),D,3.4)
for k,(a,co) in enumerate([('10 µm weave',T),('15 µm alias',R),('Red samples',D)]):
    xx=16+135*k
    if k==2:dot(xx+9,166,D,3.4)
    else:line(xx,166,xx+17,166,co,2.1)
    txt(xx+23,166,a,co,10.1,'left',1)
end()


# Timing experiments. Times are in ms. Positive row numbers run down the page.
start('curtain41',228)
head(16,'Exposure of the marked row')
for x,color,label in [(17,B,'Front curtain'),(153,W,'Open'),(249,R,'Rear curtain')]:
    box(x,32,14,11,color,G if color==W else None)
    txt(x+20,37,label,D,10.5,'left')
for j,t in enumerate([1,2,3,6]):
    x=89+81*j
    txt(x+33,60,f'{t} ms',D,10.5,weight=1)
    for i,duration in enumerate([8,.25]):
        y=74+i*77
        if not j:
            txt(73,y+20,['1/125 s','1/4000 s'][i],D,11,'right',1)
            txt(73,y+38,['8 ms','0.25 ms'][i],T,10,'right')
        box(x-3,y-3,72,62,D,None,2)
        box(x,y,66,56,W)
        top=min(56,max(0,14*(t-duration)))
        bot=min(56,14*t)
        if top>0:box(x,y,66,top,R)
        if bot<56:box(x,y+bot,66,56-bot,B)
        for h in [14,28,42]:
            if h<top:line(x,y+h,x+66,y+h,'#E78E67',.65)
            if h>bot:line(x,y+h,x+66,y+h,'#79A1C1',.65)
        path([(x-10,y+24),(x-4,y+28),(x-10,y+32)],D,fill=True)
end()

start('curtain-speed41',175)
txt(98,18,'Width of the slit',D,11,weight=1)
txt(310,18,'Time at a fixed row',D,11,weight=1)
line(202,10,202,163,L,1)
for i in [0,1]:
    y=60+68*i
    txt(16,y-8,['Early','Later'][i],G,10,'left')
    txt(16,y+8,str(i+1)+' mm',D,11,'left',1)
    x=68
    a=6*(i+1)
    box(x,y-26,76,52,W,D)
    box(x,y-26,76,26-a,R)
    box(x,y+a,76,26-a,B)
    for yy in [y-a,y+a]:line(145,yy,166,yy,D,1)
    line(160,y-a,160,y+a,D,1)
    line(222,y,396,y,G,.8)
    xx=228+i*78
    box(xx,y-7,78,14,T)
    txt(xx+39,y-20,'0.25 ms',T,10,weight=1)
    txt(xx,y+20,'Opens',B,9.5)
    txt(xx+78,y+20,'Closes',R,9.5)
end()

start('wall41',241)
head(16,'Same finishes, two ways to start','Time in ms')
for j in range(5):
    x=99+47*j
    txt(x,38,j,G,10)
    line(x,49,x,226,L,.8)
txt(341,38,'Electrons',G,9.6)
txt(389,38,'Wall',G,9.6)
for i in range(2):
    yy=53+94*i
    txt(13,yy+28,['Together','In sequence'][i],[R,T][i],11,'left',1)
    txt(13,yy+44,['together','the starts'][i],[R,T][i],11,'left',1)
    for j in range(5):
        y=yy+j*16
        x0=99+47*i*j
        x1=99+47*(j+.25)
        line(99,y+7,305,y+7,G,.6)
        box(x0,y+2,x1-x0,10,R if not i else T)
        n=round((x1-x0)/47*400)
        txt(356,y+7,f'{n:,}',D,10,'right')
    for k in range(80):
        fraction=k/79 if i==0 else 0
        v=round(235*((1+16*fraction)/17)**(1/2.2))
        box(371,yy-1+k,36,2.1,'#'+('%02x'%v)*3)
line(13,139,407,139,L,1)
end()

start('strips41',283)
head(15,'Five views of the whole panel','One photograph')
txt(46,36,'Midpoint',G,10)
txt(143,36,'One row per instant',G,10)
txt(337,36,'Assemble the rows',G,10)
box(273,58,128,198,D)
for j in range(5):
    y=49+j*46
    txt(73,y+19,f'{j+.125:.3f} ms',D,10.4,'right')
    x=84
    box(x,y,118,38,'#B8CACC')
    for colx in [22,40,58,76,94]:
        line(x+colx,y,x+colx,y+38,'#9BAFB8',.7)
    xstripe=19+19*j
    box(x+xstripe,y,5,38,W)
    z=y+2+j*7.75
    box(x,z-2,118,7,T)
    box(x+xstripe,z-2,5,7,W)
    c_y=69+j*44
    arr(x+121,z+1,271,c_y,R,1.2)
    box(273,c_y-4,128,8,T)
    box(278+xstripe,c_y-4,5,8,W)
path([(299.5+19*j,69+j*44) for j in range(5)],W,1,False)
end()

start('shadow41',219)
head(16,'The ball travels to the right','Scan from top to bottom')
for j,(label,sub) in enumerate([('Ball row','Earlier'),('Shadow row','2.96 ms later'),('Rolling shutter','Saved picture')]):
    x=12+135*j
    txt(x+62,40,label,D,11,weight=1)
    box(x,57,124,70,'#C9E4EC')
    box(x,127,124,60,T)
    for h in [140,182]:line(x, h,x+124,h,W,1.3)
    for k in (12,110):line(x+k,140,x+k-8,182,W,.7)
    bx=x+(90 if j==1 else 40)
    sx=x+(40 if j==0 else 90)
    line(x+40,59,x+40,187,D,1,True)
    if j<2:
        hr=70 if j==0 else 174
        line(x,hr,x+124,hr,R,2)
    dot(bx,70,D,9)
    dot(bx,70,'#F8ED66',8)
    c.setFillColor(col(D))
    c.ellipse(sx-12,H-178,sx+12,H-170,fill=1,stroke=0)
    if j==2:
        arr(x+40,155,x+90,155,W,1.5)
        txt(x+65,146,'15 px',W,10)
    txt(x+62,201,sub,G,10.5)
end()

start('stack-freeze41',215)
for j,heading in enumerate(['Two readers','Four local memories']):
    x=10+206*j
    txt(x+96,17,heading,D,11.2,weight=1)
    box(x,34,191,59,'#D8E8F4',None,4)
    txt(x+95,46,'Light-sensitive layer',B,10.5)
    box(x,104,191,80,L,None,4)
    for k in range(4):
        a=x+25+47*k
        active=j==0 and k>1
        box(a-18,60,36,25,W,B,3)
        txt(a,72,'Row '+str(k+1),D,9.6)
        if active:
            arr(a,53,a,63,R,1.5)
            dot(a,80,R,2)
        elif j:
            arr(a,85,a,112,T,1.3)
            box(a-16,113,32,19,T,None,2)
            txt(a,122,'Held',W,9.3)
            line(a,132,a,141,T,.9)
            line(a,141,x+96,141,T,.9)
        else:
            arr(a,85,a,112,T,1.3)
            box(a-20,113,40,23,T,None,3)
            txt(a,124,'Read',W,10)
    if j:
        arr(x+96,141,x+96,153,T,1.4)
        tag(x+96,164,'Row readout',119,20,W,D)
    else:
        txt(x+95,152,'Rows 3 and 4 are still',D,10.1)
        txt(x+95,167,'collecting light.',D,10.1)
    txt(x+95,200,['Finish a pair at a time','Finish all four together'][j],T,10.4,weight=1)
end()

start('sync41',262)
head(17,'When does the light arrive?', 'Time in ms')
for j in range(7):
    x=101+19*j*2
    txt(x,38,2*j,G,10)
    line(x,50,x,241,L,.85)
txt(382,38,'Flash only',G,10)
for j,(label,t) in enumerate([('Single',8),('Single',.25),('HSS',.25)]):
    y=58+j*68
    txt(11,y+12,label,D,11,'left',1)
    txt(11,y+30,['1/125 s','1/4000 s','1/4000 s'][j],D,10,'left')
    # A continuous band between the opening and closing times.
    path([(101,y),(101+19*t,y),(177+19*t,y+46),(177,y+46)],'#A7DCD7',fill=True)
    for m in [0,t]:
        line(101+19*m,y,177+19*m,y+46,T,1.4)
    if j<2:
        x=101+19*([6,2.125][j])
        line(x,y-6,x,y+52,R,1.4)
        dot(x,y+23,R,2.6)
    else:
        for x in np.arange(101,181.75,1.9):
            line(x,y-2,x,y+48,R,.68)
        txt(262,y+14,'Rapid pulses',R,10.5,weight=1)
        txt(262,y+31,'throughout travel',D,10)
    box(357,y,50,46,[Y,D,'#B78664'][j],D)
    if j==1:box(357,y+21.56,50,46/16,Y)
    if j<2:line(11,y+57,409,y+57,L,.9)
end()

start('terminal41',176)
head(16,'Two glints after the diode has filled','Time →')
for x in [106,327,400]:
    line(x,38,x,151,G,.7,True)
txt(215,39,'Early overflow drains away',G,10.5)
txt(364,39,'Retained',T,10.5,weight=1)
for j,lab in enumerate(['Light','Long interval','Short interval']):
    y=69+j*32
    txt(95,y,lab,D,10.5,'right')
    line(106,y,400,y,G,.8)
    if j==0:
        for x in [203,359]:
            path([(x-9,y),(x-3,y-16),(x+3,y-16),(x+9,y)],R,fill=True)
    else:
        x=106 if j==1 else 327
        box(x,y-8,400-x,16,[G,B,T][j])
        txt((400+x)/2,y,['','T₀','T₁'][j],W,10.5,weight=1)
txt(107,161,'Start',G,10.5)
txt(309,161,'Reset ends',G,10.5)
txt(391,161,'End',G,10.5)
end()


# ISO and HDR. The model has a 4,000-code range above black.
start('iso42-jersey',192)
head(16,'A dark jersey at 1/1000 second','Simulated RAW crops')
# Same expected exposure. The first two versions reuse the identical noisy array.
rng42=np.random.default_rng(428)
yy,xx=np.mgrid[:104,:120]
u=xx-.20*yy-5*np.cos(yy/25)
texture=16+2*np.cos(u/9)+1.2*np.sin((xx+yy)*1.4)
for shift in (25,36):
    texture+=12*np.exp(-((u-shift)/2.15)**2)*(.80+.20*np.cos(yy*1.0))
texture+=8*np.exp(-((u-80)/10)**2)
low=rng42.poisson(texture)+rng42.normal(0,np.sqrt(65),texture.shape)
hi=rng42.poisson(texture)+rng42.normal(0,np.sqrt(2),texture.shape)
for j,(im,lbl,grade) in enumerate([(low/8,'Low ISO','As shot'),(low,'Same file','Lifted three stops'),(hi,'High ISO','Matched brightness')]):
    x=12+135*j
    # Identical tone response for all three renderings.
    shade=np.clip(im/75,0,1)**(1/2.2)
    rgb=np.clip(shade[...,None]*np.array([181,213,225]),0,255).astype(np.uint8)
    c.drawImage(ImageReader(Image.fromarray(rgb)),x,H-140,125,108)
    txt(x+62,155,lbl,D,10.6,weight=1)
    txt(x+62,174,grade,G,9.9,width=124)
end()

start('iso42-triangle',203)
head(16,'Same scene and aperture','f/2.8')
for x,title in [(148,'ISO 800'),(325,'ISO 6400')]:
    txt(x,44,title,D,11,weight=1)
for i,(speed,charge) in enumerate([('1/1000','100 electrons'),('1/125','800 electrons')]):
    y=83+i*79
    txt(34,y,speed,D,10.4,weight=1)
    for j in range(2-i):
        x=148+j*177
        box(x-75,y-25,150,50,W,T if i else B,4)
        txt(x,y-9,charge,T if i else B,11,weight=1)
        txt(x,y+10,'3-stop lift' if not (i+j) else 'No lift',D,10.5)
arr(226,83,247,83,B)
arr(148,111,148,135,T)
txt(325,146,'Same shutter time above.',G,10.3)
txt(325,164,'Eight times the light',T,10.3,weight=1)
txt(325,179,'at left.',T,10.3,weight=1)
end()

start('iso42-chain',199)
head(16,'One difference between two folds','Converter error in rust')
for j in range(2):
    y=74+j*82
    txt(12,y-32,['Digital lift after conversion','Analog gain before conversion'][j],D,11,'left',1)
    for i,(x,w,first,second) in enumerate([(58,93,'At the input','2 mV'),(201,134,'At the converter',['2 ± 1 mV','16 ± 1 mV'][j]),(358,99,'Same scale',['16 ± 8','16 ± 1'][j])]):
        box(x-w/2,y-20,w,40,W,None,4)
        txt(x,y-8,first,G,9.8)
        txt(x,y+8,second,D if not i else R,11.4,weight=1)
    for i,(x,a) in enumerate([(106,132),(270,307)]):
        arr(x,y+5,a,y+5,T)
        txt((x+a)/2,y-6,'×8' if i!=j else '×1',T,9.6,weight=1)
txt(210,187,'The last column uses the same output units in both rows.',G,10.2)
end()

start('iso42-ruler',176)
head(16,'Two inputs, 1.1 and 1.4 mV','One step per mV')
for j in range(2):
    y=62+j*64
    txt(12,y-5,['Unity gain','Gain of 8'][j],D,10.6,'left',1)
    txt(12,y+12,['1 and 1','9 and 11'][j],G,10.1,'left')
    for i in range(13):
        x=117+i*23
        box(x-11,y-9,22,18,W if i%2 else '#D8E8E5')
        txt(x,y,i,D,10)
    for k,qv in enumerate([1.1,1.4]):
        x=117+23*qv*[1,8][j]
        arr(x,y+(-27 if k==0 else 27),x,y+(-10 if k==0 else 10),[T,R][k],1.4)
        txt(x+6,y+(-22 if k==0 else 22),f'{qv*[1,8][j]:.1f}',[T,R][k],10,'left',1)
end()

start('iso42-budget',200)
head(16,'One thread, 16 electrons','Variance in electrons²')
for x,co,lab in [(15,B,'Photons'),(115,D,'Early read'),(226,R,'Late read')]:
    box(x,36,13,11,co)
    txt(x+19,41,lab,D,10.5,'left')
txt(370,42,'Total rms',G,10.1)
for i,a in enumerate([1,2,4,8]):
    y=72+i*34
    txt(74,y,f'Gain {a}×',D,10.7,'right',1)
    x=85
    for val,co in [(16,B),(1,D),(64/a**2,R)]:
        box(x,y-10,val*3,20,co)
        if val>=10:txt(x+val*1.5,y,f'{val:g}',W,10.2,weight=1)
        x+=val*3
    txt(370,y,f'{sqrt(17+64/a**2):.2f}',D,11.4,weight=1)
end()

def scale_table(key,caption,labels,rows,xs,widths,highlight,ht=31):
    start(key,68+len(rows)*ht)
    head(17,caption)
    for x,w,h in zip(xs,widths,labels):
        txt(x,44,h,G,10.4,weight=1,width=w)
    for j,row in enumerate(rows):
        y=70+j*ht
        for k,(x,w,entry) in enumerate(zip(xs,widths,row)):
            fill=highlight(j,k)
            box(x-w/2,y-ht*.45,w,ht*.90,fill,None,2.6)
            txt(x,y,entry,R if fill==Y else D,10.6,weight=(not k or fill==L),width=w-4)
    end()
scale_table('iso42-knee','At what gain does the white number clip?',
    ['Gain','Thread rms','Ceiling','Number','Clock'],
    [[f'{a}×',f'{sqrt(17+64/a**2):.2f} e⁻',f'{40000//a:,} e⁻',
      'Clips' if a>8 else 'Fits','Clips' if a>1 else 'Fits'] for a in [1,2,4,8,16,32]],
    [38,110,199,286,369],[51,84,86,80,75],
    lambda j,k:Y if (j>3 and k==3) or (j>0 and k==4) else L if (j==3 and k<=3) or (j==0 and k==4) else W,26)

start('iso42-switch',182)
for j in range(2):
    x=10+205*j
    txt(x+97,18,['High conversion gain','Low conversion gain'][j],T,11.1,weight=1)
    box(x+3,35,187,107,W,None,4)
    for dx,w,cell,txtc in [(18,41,'2 fF',B),(97,77,'4 fF',T if j else G)]:
        v=x+dx
        box(v,73,w,47,F,txtc)
        if j or dx==18:box(v+1,119-42/(3 if j else 1),w-2,42/(3 if j else 1),T)
        txt(v+w/2,59,cell,txtc,10.6,weight=1)
    switch(x+78,101,j)
    txt(x+97,131,'100 electrons',G,10.5)
    txt(x+97,160,['8.01 mV','2.67 mV'][j],D,13,weight=1)
end()
scale_table('iso42-step','How a switch can hide behind a smooth ISO dial',
    ['Camera setting','ISO 400','ISO 800'],
    [('Node scale','25 µV/e⁻','75 µV/e⁻'),('Column gain','3×','2×'),('At converter','75 µV/e⁻','150 µV/e⁻'),('Follower noise','3 e⁻','1 e⁻')],
    [89,226,350],[153,114,116],lambda j,k:L if k and j>=2 else W)

start('hdr42-bracket',206)
head(16,'Two photographs of the empty bench','Time in ms')
for i in range(0,17,2):
    x=114+17*i
    txt(x,40,i,G,10)
    line(x,51,x,187,L,.8)
for j,lab in enumerate(['Bracket time','Bracket gain']):
    y=77+j*77
    txt(14,y,lab,D,10.7,'left',1)
    line(114,y,386,y,G,.7)
    for x,span,co,desc in [(114,3 if not j else 6,B,'3 ms' if not j else '6 ms'),(284,6,T,'6 ms')]:
        box(x,y-13,17*span,26,co,None,2)
        txt(x+8.5*span,y,desc,W,10.7,weight=1)
        txt(x+8.5*span,y+26,'8× gain' if x==284 and j else '1× gain',co,10.4)
end()

scale_table('hdr42-ledger','Same six milliseconds in each frame',
    ['Subject','Electrons','1× gain','8× gain'],
    [('Dark stripe','16','1.6','12.8'),('Light stripe','24','2.4','19.2'),('Letter edge A','24,000','2,400','Clipped'),('Letter edge B','32,000','3,200','Clipped')],
    [68,176,269,361],[114,95,85,87],lambda j,k:Y if (j>=2 and k==3) else L if (j<2 and k==3) or (j>=2 and k==2) else W)

def keyboard42(center):
    yy,xx=np.mgrid[0:300,0:330]/3
    rgb=np.empty((*xx.shape,3))
    rgb[:]=[239,236,219]
    rgb[xx%22<1.2]=[60,75,78]
    rgb[(yy<41)&(np.minimum(xx%22,22-xx%22)<5.8)&(xx<80)]=[31,47,59]
    samples=np.zeros_like(xx)
    for offset in np.linspace(-6,6,61):
        samples+=((xx-center-offset)**2+np.maximum(yy-64,0)**2<12**2)/61
    return rgb+(np.array([162,87,55])-rgb)*samples[...,None]

start('hdr42-motion',191)
head(16,'One finger on a white key','Ten ms between starts')
early42=keyboard42(37)
late42=keyboard42(57)
for j,(v,lab,note) in enumerate([(early42,'First frame','Center at 37 px'),(late42,'Second frame','Center at 57 px'),((early42+late42)/2,'Equal blend','Two edges')]):
    x=12+j*135
    txt(x+62,42,lab,D,10.6,weight=1)
    c.drawImage(ImageReader(Image.fromarray(np.uint8(v))),x,H-161,124,108)
    arr(x+64.25,157,x+64.25,123,T,1.8)
    txt(x+62,176,note,G,10.4)
end()

start('hdr42-rows',193)
head(16,'One exposure per site','Same scene on each side')
for j,lab in enumerate(['Light at the sensor','What the rows report']):
    x=87+164*j
    txt(x+77,42,lab,D,10.5,weight=1)
    for k in range(12):
        y=57+10.5*k
        high=k%4>=2
        if not j and not k%2:
            txt(76,y+10,'High gain' if high else 'Low gain',T if high else B,9.7,'right',1)
        box(x,y,153,10,'#486477')
        if k in [2,3] or 6<=k<11:
            for i,shade in enumerate(['#F5B357','#F8DB89']):
                box(x+21+i*55,y,55,10,W if j and high else shade)
        if j:box(x+143,y,10,10,T if high else B)
end()

# Plot the noise cost of each gain change including the common shot term.
start('hdr42-seam',242)
head(16,'SNR loss relative to photon noise','dB')
def seam_x(n):return 66+332*np.log10(n/100)/np.log10(800)
for j,parts in enumerate([[(100,950,1,B),(950,80000,40,R)],[(100,950,1,B),(950,9500,5,T),(9500,80000,40,R)]]):
    y=55+j*98
    txt(15,y-17,['Two readings','Three readings'][j],D,10.7,'left',1)
    for loss in [0,2,4]:
        txt(54,y+loss*11,str(loss),G,9.5,'right')
        line(66,y+loss*11,398,y+loss*11,'#C2D6D9',.6)
    for n in (950,9500):
        line(seam_x(n),y-10,seam_x(n),y+56,G,.7,True)
    for low,high,noise,co in parts:
        pnts=[(seam_x(n),y+110*np.log10(1+noise**2/n)) for n in np.geomspace(low,high,100)]
        path(pnts,co,2.2)
        if low>100:
            x,yp=pnts[0]
            dot(x,yp,co,2.5)
            txt(x+7,yp+(8 if yp<y+20 else 7),f'{(yp-y)/11:.2f} dB',co,9.6,'left',1)
    for n in [100,950,9500,80000]:
        txt(seam_x(n),y+67,f'{n:,}',D,9.5)
txt(220,234,'Electrons in the sleeve pixel',G,10.2)
end()
scale_table('hdr42-three','Three amplifiers after one common voltage',
    ['Input','80×','8×','1×'],
    [('Range in e⁻','1,000','10,000','80,000'),('16 e⁻','1.6%','0.16%','0.02%'),('4,000 e⁻','Clips','40%','5%'),('32,000 e⁻','Clips','Clips','40%')],
    [63,166,262,359],[103,92,90,96],lambda j,k:Y if k and j>k else L if k==j and j else W)

start('hdr42-tcg',190)
head(16,'Three readings of the same 1,000 electrons')
for j,(lab,v) in enumerate([('High','80 mV'),('Middle','27 mV'),('Low','8 mV')]):
    y=66+45*j
    txt(66,y,lab,D,10.7,'right',1)
    line(82,y,314,y,G,.8)
    for i,(x,w,ff) in enumerate([(82,44,2),(153,49,4),(229,86,14)]):
        box(x,y-13,w,26,T if i<=j else '#DDE5EB',None,2)
        txt(x+w/2,y,f'{ff} fF',W if i<=j else G,10.3,weight=1)
        if i:
            box(x-26,y-11,25,22,F)
            line(x-27,y,x-21,y,D,1.1)
            line(x-5,y,x,y,D,1.1)
            dot(x-21,y,D,1.9)
            dot(x-5,y,D,1.9)
            line(x-21,y,x-5,y if i<=j else y-10,T if i<=j else R,1.55)
    txt(364,y,v,T,11.3,weight=1)
txt(198,37,'Connected capacitance in teal',G,10.5)
txt(364,37,'Drop',G,10.5)
end()

start('hdr42-overflow',218)
head(16,'The bright side of the letter','At the end of 6 ms')
for j,lab in enumerate(['Extra capacitance available only at readout','An overflow path open during exposure']):
    y=41+91*j
    txt(14,y,lab,D,10.8,'left',1)
    tag(71,y+39,'20,000 e⁻',112,29,B,W)
    txt(71,y+65,'Photodiode',G,10.3)
    arr(130,y+39,154,y+39,T if j else R)
    tag(212,y+39,'12,000 e⁻',111,29,T if j else R,W)
    txt(212,y+65,'Kept in capacitor' if j else 'Lost to drain',G,10.3)
    tag(347,y+39,'32,000 e⁻' if j else '20,000 e⁻',114,29,L if j else Y)
    txt(347,y+65,'Available to read',G,10.3)
    if not j:line(11,y+77,409,y+77,L,1.5)
end()

# The shop sign and the binding. A stop has the same width everywhere.
start('bookshop50',166)
head(17,'Which exposures will work?','At f/4 and fixed ISO')
x0,x1,x2,x3=40,40+168*np.log2(500/400),208,376
box(x1,34,x2-x1,87,Y)
for x,s in zip((x0,x1,x2,x3),('1/500','1/400','1/250','1/125')):
    line(x,34,x,127,L if x in (x0,x3) else Y,.8,True)
    txt(x,137,s,G,10.5)
line(17,121,402,121,G,1)
arr(x1,48,14,48,T,4); dot(x1,48,T,4)
txt(105,48,'Full contrast on the sign',T,11,'left',1)
arr(x2,104,403,104,B,4); dot(x2,104,B,4)
txt(196,104,'Clean shadows on the shelf',B,11,'right',1)
txt((x1+x2)/2,76,'0.68 stop',R,11,weight=1)
arr(117,76,x1+2,76,R,1);arr(185,76,x2-2,76,R,1)
txt(209,155,'Exposure time in seconds',D,10.4)
end()

# Each bar is the whole signal, regardless of which plates carry its charge.
start('charge50',205)
head(17,'Where the thousand electrons went','Excess charge in e⁻')
for x,colr,label in [(16,T,'Original 2 fF'),(149,B,'Added 4 fF'),(277,R,'Added 14 fF')]:
    box(x,35,10,10,colr)
    txt(x+15,40,label,D,10.8,'left')
for j,(state,voltage,values) in enumerate([
    ('FD alone','80 mV',[1000]),('S1 closed','26.7 mV',[333,667]),('Both closed','8 mV',[100,200,700])]):
    y=76+j*50
    txt(14,y-8,state,D,10.8,'left',1)
    txt(14,y+8,voltage,G,10.6,'left')
    x=100
    for v,color in zip(values,(T,B,R)):
        w=v*.305
        box(x,y-15,w,30,color);txt(x+w/2,y,f'{v:,}',W,11,weight=1,width=w-4)
        x+=w
end()

# In-focus, monochromatic, uniformly illuminated slit. Both curves have
# the ORIGINAL peak as their unit, including the effect of lost light.
start('slit50',236)
head(16,'How much light reaches the gap?','Green light at 550 nm')
box(44,34,355,153,W)
for v in (0,.25,.5,.75,1):
    y=187-153*v
    line(44,y,399,y,L if v else G,.85)
    txt(37,y,f'{100*v:.0f}%',G,9.7,'right')
for n in range(3):
    x=44+154*n
    line(x,34 if n < 2 else 140,x,190,G,.75,n!=0)
    txt(x,201,('0','4.4','8.8')[n],D,10.5)
for k,color,lab,y in [(1,T,'Whole slit',49),(.5,R,'Half covered',71)]:
    pts=[(44+154*u,187-153*(k*np.sinc(k*u))**2) for u in np.linspace(0,2.30,460)]
    path(pts,color,2.1);line(224,y,248,y,color,2.4);txt(257,y,lab,color,10.7,'left',1)
yy=187-153/(pi*pi)
dot(198,187,T,3.3); dot(198,yy,R,3.3); dot(352,187,R,3.3)
txt(210,119,'10.1% of the original peak',R,10.8,'left',1)
arr(235,131,202,yy-4,R,1.3)
txt(211,221,'Distance from the center in micrometers',D,10.8)
end()
