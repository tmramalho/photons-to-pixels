"""Scale drawings and idealized circuit diagrams for the camera chapters.

Importing sketches also renders the other illustrations in the book.
Dimensions are points, with the origin at the top left.
"""
from sketches import (start, end, box, txt, tag, head, line, path, arr, dot,
                      switch, D, T, R, B, G, L, W, F, Y)

# Use the same white level in both rows.
start('threshold43',149)
head(16,'Stops below clipping','40,000 electrons at 0')
for n in range(16):
    x=398-25*n
    line(x,35,x,133,L if n else R,1 if n else 2)
    txt(x,45,str(n),G,10)
for y,stops,tone,label in [(73,14.29,T,'2 electrons  ·  read noise'),
                            (116,8.59,B,'103.85 electrons  ·  SNR 10')]:
    x=398-25*stops
    box(x,y-10,398-x,20,tone)
    txt((x+398)/2,y,f'{stops} stops',W,11,weight=1)
    dot(x,y,tone,4)
    txt(x,y+20,label,tone,10,'left')
end()

# Show the published threshold crossings, without inventing a fitted curve.
start('d30043',207)
head(15,'Nikon D300   /   ISO 100','One green channel')
box(12,30,396,159,W)
X=lambda x:60+24*x
white=X(13.89)
txt(26,46,'log₂ SNR',G,10,'left')
line(60,57,60,150,G,1)
line(60,150,396,150,G,1)
line(white,42,white,150,R,1.6,True)
txt(white-5,43,'White  13.89',R,10,'right',1)
for n in (0,3,7,9,11):
    line(X(n),150,X(n),154,G,1)
    txt(X(n),163,str(n),G,10)
for y,a,b,d,col in [(72,'2.49',5,'8.89',B),(120,'0',1.63,'12.26',T)]:
    x=X(b)
    txt(48,y,a,col,10,'right',1)
    line(60,y,x,y,col,1,True)
    line(x,y,x,150,col,1,True)
    dot(x,y,col,4)
    arr(x+5,y,white,y,col,1.2)
    txt((x+white)/2,y-11,d+' stops',col,11,weight=1)
    txt(x,163,f'{b:.2f}',col,10,weight=1)
txt(white,163,'13.89',R,10,weight=1)
txt(211,181,'log₂ of the signal in DN above black',G,10)
end()

start('nikon43',172)
head(16,'Peak photographic dynamic range','Stops')
for i in range(4):
    x=119+i*82
    line(x,34,x,148,L,1)
    txt(x,157,f'{10+i/2:g}',G,10)
for i,(n,v) in enumerate([('Z 8',11.32),('Z 6',11.06),('Z 6III',10.46),('Z 8  (DX crop)',10.61)]):
    y=45+27*i
    tone=B if i==3 else T
    x=119+164*(v-10)
    txt(18,y,n,tone,11,'left',1)
    line(119,y,x-6,y,G,1,True)
    dot(x,y,tone,5)
    txt(x+11,y,f'{v:.2f}',tone,11,'left',1)
end()

start('curtains43',178)
head(16,'Focal-plane shutter','Side view')
box(14,32,392,132,W)
txt(92,46,'Aperture',G,10,weight=1)
txt(303,46,'Curtains',D,10,weight=1)
txt(375,46,'Sensor',T,10,weight=1)
for y in [72,98,124]:
    for entrance in [80,98,116]:
        x=367 if y==98 else 323
        line(91,entrance,x,entrance+(y-entrance)*(x-91)/276,
             T if y==98 else '#B0BDC7',1)
for y in (56,121):box(88,y,7,20,G)
for y in (56,108):box(323,y,9,33,D)
for i in range(-4,5):box(367,94+i*9,13,8,T if i==0 else L)
for y in (82,113):arr(300,y-12,300,y+9,R,1.6)
txt(355,152,'One row exposed',T,10,weight=1)
txt(28,152,'Light travels to the right',G,10,'left')
end()

start('electronic43',156)
head(16,'Electronic shutter','One row over time')
for i,(title,action,count) in enumerate([('1   Reset','Old charge leaves',0),
                                          ('2   Exposure','Charge builds up',6),
                                          ('3   Transfer','Charge moves to FD',0)]):
    x=10+134*i
    box(x,31,130,115,W)
    txt(x+65,45,title,D,11,weight=1)
    for j in range(3):arr(x+16+j*15,59,x+22+j*15,78,R,1.4)
    for j,w in [(11,48),(81,40)]:
        path([(x+j,84),(x+j,111),(x+j+w,111),(x+j+w,84)],G,1.5)
    if i==1:box(x+67,84,6,27,D)
    else:arr(x+48,98,x+84,98,T)
    if i==0:arr(x+91,98,x+114,71,T)
    if i:
        for j in range(6):dot(x+(88 if i==2 else 22)+11*(j%3),105-10*(j//3),T,3.3)
    txt(x+65,131,action,T,10,weight=1)
end()

# Switched-capacitor amplifiers. Each input is AC coupled. The feedback
# switch for reset is shown once and omitted in the later array diagrams.
def series_cap(x,y,value,tone=T):
    for a in (-3,3):
        line(x+a,y-10,x+a,y+10,tone,2.4)
    line(x-20,y,x-3,y)
    line(x+3,y,x+20,y)
    txt(x,y-17,value,tone,10,weight=1)

def opamp(x,y):
    # y is the inverting terminal
    triangle=[(x,y-9),(x+44,y+8),(x,y+25),(x,y-9)]
    path(triangle,B,1.6)
    txt(x+9,y+1,'−',B,11,weight=1)
    txt(x+9,y+15,'+',B,11,weight=1)
    line(x-9,y+16,x,y+16)
    txt(x-13,y+18,'Vref',G,10,'right')

start('pga43',226)
head(16,'One adjustable column amplifier','Gain ×8 shown')
box(11,31,398,152,W)
opamp(201,147)
series_cap(102,147,'800 fF')
line(24,147,82,147)
line(122,147,201,147)
line(245,155,394,155)
for x,y in [(155,147),(306,155)]:
    line(x,y,x,50)
    for h in (y,86,124):dot(x,h,D,2.4)
line(155,50,213,50)
switch(230,50,False)
line(247,50,306,50)
txt(315,49,'Reset',D,10,'left')
for y,v in [(86,'700 fF'),(124,'100 fF')]:
    line(155,y,210,y)
    series_cap(230,y,v)
    if y==86:
        line(250,y,259,y)
        switch(276,y,False)
        line(293,y,306,y)
        txt(314,y,'Gain switch',R,10,'left')
    else:line(250,y,306,y)
txt(22,162,'−10 mV',B,11,'left',1)
txt(397,141,'+80 mV',T,11,'right',1)
tag(108,204,'Open    800 / 100 = 8',187,26,L,T)
tag(312,204,'Closed    800 / 800 = 1',187,26,W,D)
end()

start('noise43',168)
head(16,'One thread, 16 electrons on average')
txt(15,36,'Output units   /   1 unit per electron at unity gain',G,10,'left')
xs=[147,201,254,308,372]
for x,s in zip(xs,['Mean','Shot','Early','Late','Total rms']):txt(x,59,s,G,10,weight=1)
for i,row in enumerate([('Unity',16,4,1,8,9),('Analog ×8',128,32,8,8,'33.94'),('Digital ×8',128,32,8,64,72)]):
    y=83+i*30
    box(11,y-14,398,27,W)
    txt(20,y,row[0],D,11,'left',1)
    for j,(x,value) in enumerate(zip(xs,row[1:])):
        tone=T if i==1 else R if i==2 else D
        txt(x,y,str(value),tone if j>=3 else D,11,weight=j>=3)
end()

def branches(key,signal,rows):
    height=99*len(rows)+48
    start(key,height)
    head(16,'One follower drives every input','Reset switches omitted')
    box(10,31,400,height-42,W)
    mid=91+49.5*(len(rows)-1)
    tag(48,mid-24,'Follower',68,21,L,T)
    line(48,mid-14,48,mid)
    line(48,mid,87,mid)
    txt(48,mid+13,signal,B,10,weight=1)
    line(87,91,87,91+99*(len(rows)-1),B,1.8)
    dot(87,mid,B,3)
    for i,(cf,gain,output) in enumerate(rows):
        y=91+99*i
        series_cap(130,y,'800 fF')
        line(87,y,110,y,B)
        line(150,y,214,y)
        opamp(214,y)
        line(258,y+8,320,y+8)
        for x,b,u in [(181,y,215),(286,y+8,255)]:
            dot(x,b,D,2.1)
            path([(x,b),(x,y-32),(u,y-32)],D,1.5)
        series_cap(235,y-32,f'{cf} fF')
        txt(351,y-25,f'Gain ×{gain}',B,11,weight=1)
        tag(361,y+8,'ADC',84,23,L,T)
        txt(361,y+32,output,R if i==0 and len(rows)==3 else T,11,weight=1)
    end()

branches('split43','−10 mV',[(100,8,'+80 mV'),(800,1,'+10 mV')])
branches('threeamps43','−40 mV',[(10,80,'Clips'),(100,8,'+320 mV'),(800,1,'+40 mV')])

def capacitor(x,y,name,connected,implicit=False):
    tone=T if connected else G
    line(x,y,x,y+21,tone,2,implicit)
    line(x,y+27,x,y+42,G,1.4,implicit)
    for v,t in [(21,tone),(27,G)]:line(x-12,y+v,x+12,y+v,t,2.3)
    dot(x,y,tone,2.7)
    txt(x+17,y+25,name,tone,10,'left',1)

def pixel(y,values,on=0,implicit=False):
    # Top path is PD -> TX -> FD -> additional capacitance -> RST.
    tag(33,y,'PD',39,22,L,T)
    line(53,y,60,y)
    switch(77,y,False)
    txt(77,y-20,'TX',G,10,weight=1)
    line(94,y,114,y,T,2)
    xs=[114,250] if len(values)==2 else [114,214,314]
    for j,(left,right) in enumerate(zip(xs,xs[1:]),1):
        x=(left+right)/2
        line(left,y,x-17,y,T if j<=on+1 else G,2)
        line(x+17,y,right,y,T if j<=on else G,2)
        switch(x,y,j<=on)
        name=f'BIN{j}' if implicit else 'S' if len(values)==2 else f'S{j}'
        txt(x,y-20,name,R,11,weight=1)
    if not implicit:
        line(xs[-1],y,344,y,T if on==len(values)-1 else G,2)
        switch(361,y,False)
        line(378,y,398,y)
        dot(398,y,D,2.4)
        txt(361,y-20,'RST',G,10,weight=1)
        txt(399,y+14,'Supply',G,10,'right')
    # The buffer input senses FD without conducting the photodiode packet.
    line(114,y,114,y-45,T,2)
    line(114,y-45,144,y-45,T,2)
    txt(123,y-14,'FD',T,10,'left',1)
    path([(144,y-58),(144,y-32),(176,y-45),(144,y-58)],B,1.7)
    arr(176,y-45,198,y-45,B)
    txt(205,y-45,'Follower output',B,10,'left')
    line(xs[0],y+42,xs[-1],y+42,G,1.4)
    for j,x in enumerate(xs):
        capacitor(x,y,values[j],j<=on,implicit and j>0)
    txt(xs[0]-8,y+42,'Fixed voltage',G,10,'right')

start('dcg43',308)
for i in range(2):
    y=16+i*151
    head(y,['High gain   /   S open','Low gain   /   S closed'][i],
         ['1,000 electrons on 1 fF','1,000 electrons on 16 fF'][i])
    box(10,y+13,400,120,W)
    pixel(y+78,['1 fF','15 fF'],i)
    tag(357,y+33,['−160 mV','−10 mV'][i],83,22,L,T)
end()

start('tcg43',189)
head(16,'Three conversion gains','Before closing either switch')
box(10,29,400,121,W)
pixel(94,['2 fF','4 fF','14 fF'])
for x,t in [(77,'FD alone   2 fF'),(207,'S1 only   6 fF'),(344,'Both closed   20 fF')]:
    tag(x,168,t,126,23,L,T)
end()

start('residual43',202)
head(16,'Where are the 30,000 electrons?')
for x,n in [(61,'Operation'),(167,'Diode'),(250,'On node'),(353,'Voltage drop')]:
    txt(x,42,n,G,10,weight=1)
for i,(op,n,c,v) in enumerate([('Before TX',0,1,'0'),('First TX',6000,1,'0.960'),('S closed',6000,16,'0.060'),('Second TX',30000,16,'0.300')]):
    y=67+35*i
    box(11,y-15,398,33,W)
    txt(22,y,op,D,11,'left',1)
    for x,m,tone in [(167,30000-n,B),(250,n,T)]:
        txt(x,y-4,f'{m:,}',tone,11,weight=1)
        box(x-34,y+7,68,4,F)
        if m:box(x-34,y+7,68*m/30000,4,tone)
    txt(353,y-5,v+' V',R if i==1 else D,10,weight=1)
    txt(353,y+8,f'on {c} fF',G,10)
end()

start('pairs43',245)
head(16,'Six samples around one transfer','RST stays open')
xs=[67,135,198,271,366]
for x,h in zip(xs,['Sample','S1','S2','Node','Match']):txt(x,42,h,G,10,weight=1)
rows=[('Closed','Closed','20 fF','Low',B),('Closed','Open','6 fF','Middle',R),
      ('Open','Open','2 fF','High',T)]
for i,(a,b,c,k,tone) in enumerate(rows+rows[::-1]):
    y=66+26*i+25*(i>=3)
    box(12,y-12,396,24,W)
    for x,v in zip(xs,['Reference' if i<3 else 'Signal',a,b,c,k]):
        txt(x,y,v,tone if x>209 else D,10.5,weight=x>209)
    dot(392,y,tone,2)
for i,(*_,tone) in enumerate(rows):
    x=413-5*i
    y=66+26*i
    path([(392,y),(x,y),(x,287-y),(392,287-y)],tone,1.25)
tag(201,143.5,'One TX pulse transfers 1,000 electrons',376,22,L,T)
end()

start('bin43',239)
head(16,'Binning switches as gain controls','Equivalent circuit')
box(10,29,400,123,W)
pixel(94,['Node','Wire 1','Wire 2'],implicit=True)
for j,(s,v) in enumerate([('Both open','152'),('BIN1 closed','38'),('Both closed','21')]):
    x=76+134*j
    tag(x,174,s,123,23,L,T)
    txt(x,200,v+' µV/e⁻',B,12,weight=1)
txt(210,223,'Measured with unity column gain',G,10)
end()
