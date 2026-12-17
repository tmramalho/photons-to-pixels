"""Illustrations for the autofocus chapter. Importing schematics renders
the other introductory and circuit drawings with the same graphics helpers.
"""
import numpy as np
import schematics  # noqa: F401
from sketches import (start, end, box, txt, tag, head, line, path, arr, dot,
                      switch, D, T, R, B, G, L, W, F, Y)

# View from above. Orient the two eyes across the line of sight.
start('af-portrait',180)
head(16,'Which distance came out sharp?','View from above')
for j,(title,dx,tone) in enumerate([('Nose',-39,R),('Eye',-25,T),('Ear',8,R)]):
    x=74+136*j
    box(x-64,32,128,136,W)
    dot(x+4,89,L,36)
    path([(x-25,78),(x-39,89),(x-25,100)],L,fill=True)
    for dy in (-1,1):
        dot(x+8,89+dy*36,G,5)
        dot(x-25,89+dy*18,D,3.2)
    box(x-58,82,8,14,D)
    arr(x-50,89,x-41,89,B,1.2)
    line(x+dx,40,x+dx,135,tone,1.4,True)
    for yy in [65,77]:
        line(x-31,yy,x-19,yy,D,1)
    for xx in [x-31,x-19]:line(xx,65,xx,77,D,1)
    txt(x,151,title,tone,11,weight=1)
end()

start('af-cone',202)
head(16,'One point of light','The sheet seen head-on')
for i,(label,x) in enumerate([('Early',159),('At focus',219),('Late',279)]):
    y=58+i*53
    box(11,y-24,398,48,W)
    txt(19,y,label,G,10,'left',1)
    for h in (-20,-10,0,10,20):
        line(86,y+h,x,y+h*(219-x)/133,B,1.2)
    line(86,y-21,86,y+21,D,3)
    if i==0:
        for h in (-20,20):line(x,y+h*60/133,219,y,G,1,True)
    line(x,y-22,x,y+22,G,1.2)
    if i==1:dot(x,y,T,3)
    else:line(x,y-9,x,y+9,R,4)
    dot(358,y,T if i==1 else Y,2 if i==1 else 14)
    if i!=1:dot(358,y,R,10)
end()

def strips(key,title,rows):
    start('af-'+key,148)
    head(16,title,'Linear readings')
    for i,(label,values,tone) in enumerate(rows):
        y=38+i*55
        txt(12,y+16,label,tone,11,'left',1)
        for j,v in enumerate(values):
            x=90+j*52
            shade=int(15+2.55*v)
            box(x,y,51,30,'#'+('%02x'%shade)*3)
            txt(x+25,y+15,v,W if v<44 else D,11,weight=1)
            txt(x+25,y+41,j+1,G,9)
    end()

edge=[10,10,30,70,90,90]
strips('contrast','How abruptly does the edge change?',
       [('Soft',edge,G),('Sharp',[10]*3+[90]*3,T)])
strips('shift','Find the edge in both views',
       [('L',edge,T),('R',[10,10,18,46,78,90],R)])

start('af-peak',179)
head(15,'Sharpness score','A trial step to the right')
box(11,30,398,138,W)
line(41,129,386,129,D,1)
def peak(n):return 128-84*np.exp(-.18*n*n)
path([(210+38*n,peak(n)) for n in np.linspace(-4,4,101)],B,2)
line(134,peak(-2),286,peak(-2),G,1,True)
for n,col,label in [(-2,T,'Improves'),(2,R,'Worsens')]:
    x=210+38*n
    dot(x,peak(n),col,4)
    arr(x,peak(n)-8,x+36,peak(n+1)-8,col)
    txt(x-9 if n<0 else x+19,43 if n<0 else 57,label,col,10,weight=1)
    txt(x,142,str(n),G,10)
txt(210,142,'0',G,10)
txt(210,158,'Lens position relative to best focus',G,10)
end()

start('af-halves',205)
head(15,'Two pictures of the door','Position on the sensor')
for i,(name,gap) in enumerate([('Before focus',33),('At focus',0),('Beyond focus',-33)]):
    y=55+55*i
    box(10,y-24,400,49,W)
    txt(18,y,name,D,11,'left',1)
    for sign,tone,title in [(-1,T,'L'),(1,R,'R')]:
        v=y+sign*10
        p=262+gap*sign
        txt(119,v,title,tone,10,weight=1)
        box(134,v-8,p-134,16,D)
        box(p,v-8,390-p,16,'#E5EBEF')
        line(p,v-8,p,v+8,tone,4)
    line(262,y-24,262,y+24,'#91A6B1',1,True)
end()

start('af-reflex',218)
head(16,'A DSLR through the viewfinder','Mirrors down')
box(10,31,400,175,W)
line(363,58,363,149,T,5)
txt(362,163,'Image sensor',T,10,weight=1)
line(332,60,332,146,D,4)
txt(321,45,'Closed shutter',D,10)
line(154,135,223,66,D,5)
line(221,85,253,117,G,4)
txt(115,142,'Main mirror',D,10)
line(165,136,176,118,G,1)
txt(267,69,'Submirror',G,10)
line(261,76,242,97,G,1)
txt(70,81,'From lens',B,10,weight=1)
arr(30,101,186,101,B,2.3)
arr(188,101,188,55,T,2)
line(151,52,225,52,T,3)
txt(187,40,'To viewfinder',T,10,weight=1)
arr(190,101,235,101,R)
arr(237,102,237,165,R)
tag(237,181,'AF module',153,27,Y,R)
txt(20,181,'Folded light path',G,10,'left')
end()

start('af-lines',157)
head(15,'Two images in a dedicated module','Detector coordinates')
for i,(title,gap) in enumerate([('Too far apart',110),('Reference',89),('Too close',68)]):
    y=51+36*i
    txt(16,y,title,D,10,'left',1)
    for sign,col in [(-1,T),(1,R)]:
        center=256+sign*89
        box(center-58,y-13,116,26,W)
        for off,w in [(-12,4),(0,7),(9,2)]:
            x=256+sign*gap+off
            box(x-w/2,y-9,w,18,col)
        line(center,y-17,center,y+16,G,1,True)
end()

def arch(x,y,r):
    pts=[(x+u,y-r*.43*np.sqrt(max(0,1-(u/r)**2))) for u in np.linspace(-r,r,49)]
    path(pts,L,fill=True)
    path(pts,T,1.4)
    line(x-r,y,x+r,y,T,1.3)

start('af-sites',202)
head(16,'Which rays reach silicon?','Cross sections')
for i,(label,note) in enumerate([('Mask one side','Prefer L'),('Reverse mask','Prefer R'),('Split diode','Retain both')]):
    x=77+133*i
    box(x-63,33,126,157,W)
    txt(x,48,label,D,10,weight=1)
    arch(x,107,40)
    for sign,tone,c in [(-1,T,'L'),(1,R,'R')]:
        txt(x+sign*34,65,c,tone,10,weight=1)
        blocked=(i==0 and sign>0) or (i==1 and sign<0)
        line(x+sign*30,72,x,100,tone,1.7)
        u,v=(13,127) if blocked else (21,144)
        arr(x,100,x-sign*u,v,tone)
    if i<2:
        box(x-40 if i==0 else x,128,40,5,D)
        box(x-40,146,80,15,L if i==0 else Y)
    else:
        box(x-40,146,38,15,Y)
        box(x+2,146,38,15,L)
        txt(x-21,153,'B',R,10,weight=1)
        txt(x+21,153,'A',T,10,weight=1)
    txt(x,177,note,G,10,weight=1)
end()

start('af-circuit',185)
head(16,'Two transfer gates, one measuring node','Both gates off')
box(10,30,400,143,W)
for y,label,tone,bg in [(73,'A   80 e⁻',T,L),(133,'B   20 e⁻',R,Y)]:
    tag(67,y,label,86,29,bg,tone)
    line(110,y,132,y)
    switch(149,y,False)
    txt(149,y-20,'TX '+label[0],G,10,weight=1)
    line(166,y,207,y)
line(207,73,207,133)
line(207,103,282,103)
dot(207,103,T,3)
txt(225,92,'FD',T,11,weight=1)
line(260,103,260,59)
dot(260,103,D,2.5)
line(260,59,279,59)
switch(296,59,False)
txt(296,40,'RST',G,10,weight=1)
line(313,59,344,59)
txt(350,59,'Supply',G,10,'left')
path([(282,86),(282,120),(320,103),(282,86)],B,1.7)
arr(320,103,389,103,B)
txt(340,132,'Source follower',B,10,weight=1)
txt(340,148,'to column',G,10)
end()

start('af-reads',189)
head(16,'Voltage on the floating diffusion','Later samples →')
box(12,32,396,144,W)
path([(33,59),(147,59),(147,121),(272,121),(272,137),(386,137)],B,2.5)
for x,y,label,desc in [(79,59,'Reset','0'),(210,121,'After TX A','80'),(333,137,'After TX B','100')]:
    dot(x,y,D,3.5)
    txt(x,y-14,label,B,10,weight=1)
    txt(x,159,desc+' e⁻',D,11,weight=1)
arr(161,60,161,119,T)
txt(170,82,'A',T,11,'left',1)
line(272,121,289,121,R,1)
arr(286,121,286,137,R)
txt(281,102,'B',R,11,weight=1)
end()

start('af-fit',180)
head(15,'Trial displacement','Sum of squared errors')
box(12,32,396,136,W)
def gx(t):return 60+t*307
def gy(t):return 124-82*2400*(t-.6)**2/864
line(49,124,381,124,G,1)
path([(gx(t),gy(t)) for t in np.linspace(0,1,101)],B,2)
for t,h in [(0,0),(.25,0),(.5,-14),(.6,0),(.8,0),(1,0)]:
    x,y=gx(t),gy(t)
    dot(x,y,R if t==.6 else T,3.4)
    txt(x+19 if t==0 else x,y-10+h if t else y,str(round(2400*(t-.6)**2)),D,10,weight=1)
    txt(x,138,f'{t:g}',G,10)
txt(210,157,'Shift to the right in pixels',G,10)
end()

start('af-edges',153)
head(16,'Which way can we measure?','Try a sideways shift')
for i,label in enumerate(['Vertical edge','Horizontal edge','Railings']):
    x=76+134*i
    box(x-62,32,124,110,W)
    box(x-47,58,94,54,L)
    if i==0:box(x-47,58,47,54,D)
    elif i==1:box(x-47,58,94,27,D)
    else:
        for u in range(-43,46,16):box(x+u,58,6,54,D)
    for v in [-1,1]:
        line(x-36,85+v*18,x+36,85+v*18,'#DB7C38',1.5,True)
        line(x+v*36,67,x+v*36,103,'#DB7C38',1.5,True)
    arr(x-23,45,x+23,45,R)
    txt(x,128,label,D,10,weight=1)
end()

start('af-quad',171)
head(16,'Four readings under one microlens')
for j,label in enumerate(['Four regions','Compare columns','Compare rows']):
    x=76+134*j
    box(x-62,31,124,129,W)
    txt(x,46,label,D,10,weight=1)
    for i,n in enumerate([10,40,30,40]):
        ix,iy=i%2,i//2
        c=L if j==0 or (ix if j==1 else iy)==0 else Y
        box(x-36+ix*37,60+iy*32,35,30,c)
        txt(x-18+ix*37,75+iy*32,str(n),D,11,weight=1)
    txt(x,140,['Total 120','40  and  80','50  and  70'][j],T,11,weight=1)
end()

start('af-iris',176)
head(16,'What a smaller pupil changes','Looking into the lens')
for j,title in enumerate(['Wide opening','Stopped down','Fixed AF windows']):
    x=76+134*j
    box(x-62,31,124,135,W)
    txt(x,46,title,D,10,weight=1)
    dot(x,99,G,41)
    dot(x,99,F,38 if j==0 else 19)
    sep=[22,11,27][j]
    if j==2:
        for k in (-1,1):box(x+sep*k-5,92,10,14,Y,R,1)
    else:
        line(x,99-sep*1.6,x,99+sep*1.6,G,.8,True)
        line(x-sep,99,x+sep,99,B,1.4)
        dot(x-sep,99,T,3.5)
        dot(x+sep,99,R,3.5)
    txt(x,152,['Wider spacing','Closer spacing','Light cut off'][j],G,10)
end()

start('af-slope',165)
head(16,'A small shift across a patch','Solid to dashed')
for j,title in enumerate(['Steep edge','Gentle slope','Flat wall']):
    x=76+134*j
    box(x-62,31,124,124,W)
    for dx,tone in [(0,T),(12,R)]:
        def signal(z):
            if j==0:return 87-33*np.tanh((z-x-dx)/10)
            if j==1:return 87-(z-x-dx)*.44
            return 87
        for z in np.linspace(x-52,x+50,52):
            if dx==0 or int(z-x+53)%6<3:line(z,signal(z),z+2,signal(z+2),tone,1.6)
        dot(x,signal(x),tone,2.5)
    line(x,51,x,124,G,.8,True)
    txt(x,141,title,D,10,weight=1)
end()

start('af-dim',152)
head(16,'One edge, sixteen pairs','Shift uncertainty in pixels')
for i,(a,b,u) in enumerate([('48 e⁻ per half','20 e⁻ per pixel',.127),('12 e⁻ per half','5 e⁻ per pixel',.283)]):
    y=56+i*56
    box(11,y-23,398,47,W)
    txt(20,y-8,a,D,10,'left',1)
    txt(20,y+9,b,G,10,'left')
    box(126,y-7,218,14,F)
    box(126,y-7,218*u/.3,14,T if i==0 else R)
    txt(376,y,f'{u:.3f}',T if i==0 else R,11,weight=1)
end()

start('af-time',173)
head(16,'How old is the distance estimate?','6 m/s toward us')
box(11,31,398,130,W)
for a,b,label,col in [(0,10,'Read and decide',B),(10,25,'Move lens',T),(25,30,'Wait',R)]:
    x=36+a*11.6
    box(x,71,(b-a)*11.6-1,28,col)
    txt(x+(b-a)*5.8,85,label,W,10,weight=1,width=(b-a)*11.6-4)
for i,n in enumerate([0,10,25,30]):
    x=36+n*11.6
    txt(x,54,f'{n} ms',D,10,weight=1)
    line(x,61,x,69,G,1)
    txt(x,116,f'{10-n*.006:.2f} m',D,10,weight=1)
txt(210,143,'Distance to the eye at each instant',G,10)
end()

start('af-lead',208)
head(16,'Predicting the next distance','Approaching at 6 m/s')
box(10,31,400,165,W)
def tx(t):return 202+5.6*t
def ty(d):return 92-(d-10)*320
for t in [-20,0,30]:
    line(tx(t),41,tx(t),160,L,1)
    txt(tx(t),175,['−20 ms','Now','+30 ms'][[-20,0,30].index(t)],G,10)
for n in [10.12,10,9.82]:
    line(65,ty(n),390,ty(n),L,1)
    txt(57,ty(n),f'{n:.2f} m',G,10,'right')
line(tx(-20),ty(10.12),tx(0),ty(10),T,2.5)
line(tx(0),ty(10),tx(30),ty(9.82),T,2,True)
line(tx(0),ty(10),tx(30),ty(10),R,1.5,True)
for t in [-20,0]:dot(tx(t),ty(10-.006*t),T,4)
dot(tx(30),92,R,5)
dot(tx(30),92,W,3)
txt(312,77,'Hold last reading',R,10,weight=1)
txt(244,150,'Aim for the next exposure',T,10,weight=1)
arr(382,92,382,150,B,1.4)
txt(352,122,'18 cm',B,10,weight=1)
end()

def runner(x,y,tone):
    dot(x,y-23,tone,6)
    path([(x-6,y-14),(x+7,y-14),(x+5,y+6),(x-6,y+6)],tone,fill=True)
    path([(x-15,y-1),(x-9,y-13),(x+9,y-13),(x+15,y-3)],tone,3)
    path([(x-11,y+25),(x-3,y+5),(x+3,y+5),(x+10,y+25)],tone,4)

start('af-track',164)
head(16,'Which runner should drive focus?','Three successive views')
for i,title in enumerate(['Initial selection','Partial overlap','Reacquisition']):
    x=76+134*i
    box(x-62,32,124,121,W)
    line(x-53,112,x+53,112,L,2)
    u=x+[-30,-6,30][i]
    runner(u,85,D)
    runner(x+[29,1,-28][i],94,'#92BFC7')
    v,h=(59,30) if i==1 else (54,16)
    w=16 if i==1 else 10
    path([(u-w,v),(u+w,v),(u+w,v+h),(u-w,v+h),(u-w,v)],R,1.5)
    txt(x,138,title,D,10,weight=1)
end()
