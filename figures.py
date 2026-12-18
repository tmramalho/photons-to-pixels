"""Regenerate with Python, NumPy, SciPy and Matplotlib. All dimensions schematic unless labeled."""
from pathlib import Path
Path('fig').mkdir(exist_ok=True)
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt,patches as pa
import numpy as np
from scipy.special import j1
from scipy.ndimage import gaussian_filter,zoom
D,T,R,B,Y,L='#112D40','#007979','#BB482B','#427594','#E4AC46','#DAEEED'
mpl.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':D,'text.color':D,'axes.labelcolor':D,'xtick.color':D,'ytick.color':D,'pdf.fonttype':42,'axes.prop_cycle':mpl.cycler('color',[T,R,B,Y,D]),'lines.linewidth':1.8,'legend.frameon':False,'legend.fontsize':8.2})
def save(n):
 plt.savefig('fig/'+n+'.pdf',bbox_inches='tight',pad_inches=.06,dpi=240);plt.close()
def axes(x,y,h=2.45):
 global a
 f,a=plt.subplots(figsize=(4.8,h));a.set(xlabel=x,ylabel=y);a.grid(alpha=.18);return a
def frame(h=5):
 global a
 f,a=plt.subplots(figsize=(5.1,.51*h));a.set(xlim=(0,10),ylim=(0,h));a.axis('off')
def lab(x,y,s,c=D,size=9,**kw):
 a.text(x,y,s,color=c,ha='center',va='center',fontsize=size,**kw)
def box(x,y,w,h,s='',c=L,tc=D,fs=9):
 a.add_patch(pa.Rectangle((x,y),w,h,color=c,lw=0))
 if s:lab(x+w/2,y+h/2,s,tc,fs)
def line(x,y,c=D,w=1.4,**kw):a.plot(x,y,color=c,lw=w,**kw)
def arr(x,y,X,Z,c=R):a.annotate('',(X,Z),(x,y),arrowprops=dict(arrowstyle='->',color=c,lw=1.6))
def dot(x,y,c=D):a.plot(x,y,'o',ms=4,c=c)
def airy(r):
 v=np.maximum(r,1e-8);return (2*j1(v)/v)**2
def lens(v):
 v=np.clip(v,0,1);return 2/np.pi*(np.arccos(v)-v*np.sqrt(1-v*v))
rng=np.random.default_rng(72)
f=plt.figure(figsize=(6,8.88),facecolor=D)
a=f.add_axes([0,0,1,1]);a.axis('off');a.set(xlim=(0,6),ylim=(0,8.88))
x,y=np.meshgrid(np.linspace(-4,4,1400),np.linspace(-4,4,1400))
r=np.hypot(x,y);z=airy(r*5.85)**.32
cm=mpl.colors.LinearSegmentedColormap.from_list('spot',[D,'#12556A','#32C7BF','#FFE4AA','#FFF7D8'])
a.imshow(z,cmap=cm,extent=(-1.45,6.55,-.4,7.6),alpha=np.minimum(1,np.clip(3.88-r,0,1)*.83))
for i in range(25):
 for j in range(17):
  u=i*.24;v=j*.24+1.2
  if u+v>5.95 and u+v<10.55:
   q=airy(np.hypot(u-2.55,v-3.6)*5.85)**.32
   a.add_patch(pa.Rectangle((u,v),.223,.223,color=cm(float(min(1,q*1.6+.08*rng.random()))),lw=0))
f.savefig('fig/cover.pdf',dpi=250);plt.close()
for i in range(1,7):
 frame(4)
 for j in range(56):
  x=j*.18+.05
  v=[np.exp(-.17*(x-5)**2),.22+.61*(j%8<4),.17+.19*(j//14),np.sqrt(airy(3*(x-5))),.72*np.abs(np.sin(x**2*.09)),rng.random()**3][i-1]
  box(x,0,.135,.13+3.7*v,c=[D,B,T,R][j//14])
 save('part'+str(i))
x=np.linspace(400,800)
axes('Wavelength (nm)','Photons per femtojoule');a.plot(x,x/0.1986446);a.scatter([550],[550/.1986446],color=R);lab(617,2640,'550 nm  /  2,769');save('photon')
frame()
x=np.linspace(.4,9.6,200);line(x,1.35-.04*(x-4)**2,T,2);line(x,2.7+.085*(x-7.3)**2,B,2);arr(4,1.38,4,2.7);arr(4,2.7,7.3,2.7);lab(5.6,2.38,'phonon');lab(3,2,'photon');lab(6.9,4.2,'conduction band',B);lab(4,.62,'valence band',T);arr(.2,0,.2,4.8,D);lab(.5,4.7,'E');arr(.2,0,9.7,0,D);lab(9.8,.3,'k');save('bands')
axes('Depth (µm)','Fraction absorbed');x=np.linspace(0,10,400)
for d in [.3,3,10]:a.plot(x,1-np.exp(-x/d),label=str(d)+' µm')
a.legend(loc='lower right');save('depth')
f,aa=plt.subplots(2,1,figsize=(5,2.9),sharex=True)
x=np.array([-3,-2,-2,0,0,1,1,2])
for a,v,s in zip(aa,[[0,0,-1,-1,2,2,0,0],[0,0,0,-2,-2,0,0,0]],['Charge density','Electric field']):
 a.axhline(0,c=D,lw=.6);a.axvline(0,c=D,lw=.6,ls=':');a.fill_between(x,v,color=L);line(x,v,T);a.set(ylabel=s,yticks=[])
a.set_xlabel('Position   /   p side to n side  (relative units)');save('junction')
frame(4.4);box(.2,.1,9.6,2.65,'','#E6EDF1');lab(5,.49,'p-type body')
box(.6,1.05,4.7,1.47,'buried n region',B,'white');box(.6,2.52,4.7,.25,c=R);lab(2.85,3.1,'p+ pinning layer',R);box(5.22,2.9,2.42,.53,'TX gate',T,'white');box(7.57,1.9,1.81,.85,'n+ FD',B,'white')
for i in range(4):arr(.9+i,4.3,.9+i,3.45,Y)
arr(4.6,2.16,7.45,2.35);lab(6.24,1.7,'transfer',R);save('ppd')
axes('Mean collected electrons','Signal / rms noise');x=np.logspace(-1,5,400)
for v in [1,4,16]:a.loglog(x,x/np.sqrt(x+v*v),label=f'{v} e⁻ rms')
a.legend();save('noise')
frame(5.8)
for j,v in enumerate([[1,0,0],[1,1,0],[0,1,0],[0,1,1],[0,0,1]]):
 h=5.2-j*1.12
 line(np.repeat([2,4.5,7,9.5],2),h-np.array([0]+list(np.repeat(v,2))+[0])*.72,T)
 lab(.87,h-.38,'t + '+str(j))
 for k in range(5):dot(2.85+j*1.25+k*.2,h-.53,R)
save('ccd')
frame(5.8)
def switch(x,y,s):
 line([x-.55,x+.48],[y,y+.5],T)
 for v in [-.55,.55]:dot(x+v,y)
 lab(x,y+.85,s,T)
box(.1,2.25,1.45,.9,'PPD',B,'white');line([1.55,2],[2.7]*2);switch(2.55,2.7,'TX');line([3.1,6.32],[2.7]*2);dot(4.25,2.7);lab(3.83,2.33,'FD')
line([4.25]*2,[1.46,4.02]);line([3.8,4.7],[1.46]*2);line([3.8,4.7],[1.28]*2);line([4.25]*2,[1.28,.63]);lab(4.25,.36,'reference');lab(5.15,1.38,'C');line([4.25,4.74],[4.02,4.91],T);dot(4.25,4.02);dot(4.25,5);line([4.25,6.6,6.6],[5,5,3.28]);lab(5.4,5.45,'supply');lab(3.55,4.54,'RST',T)
line([6.32]*2,[2.24,3.15]);line([6.6]*2,[2.12,3.28],T,3);lab(7.12,2.75,'SF',T);line([6.6,6.6,7.24],[2.12,1.55,1.55]);switch(7.79,1.55,'SEL');line([8.34,9.17],[1.55]*2);line([9.17]*2,[.75,4.88]);dot(9.17,1.55);lab(9.1,5.25,'column');lab(9.12,.39,'bias sink');save('pixel')
frame(5.1)
for y,s,t in [(4.3,'RST',[1.5,2.4]),(3.25,'TX',[5.05,6.1]),(2.25,'Sample',[3.6,4.25,7.65,8.3])]:
 lab(.65,y+.28,s);line([1.5]+list(np.repeat(t,2))+[9.7],[y]+[y+v for v in np.tile([0,.57,.57,0],len(t)//2)]+[y],T)
lab(.65,1,'FD');line([1.5,2.4,2.6,3,5.05,5.2,6.1,6.2,6.55,9.7],[1.59,1.59,1.37,1.45,1.45,1.6,.81,.49,.58,.58],R);lab(3.95,1,'reset');lab(8,1.13,'signal');arr(1.5,.18,9.75,.18,D);save('timing')
axes('Frequency × sample spacing','Power weighting');x=np.linspace(0,4,450);v=4*np.sin(np.pi*x)**2;a.plot(x,v,label='Instantaneous');a.plot(x,v*np.sinc(.4*x)**2,label='Averaged');a.legend(ncol=2,loc='upper center',bbox_to_anchor=(.5,1.2));save('cds')
f,aa=plt.subplots(1,2,figsize=(5,2.3),sharey=True)
for a in aa:a.axhline(.68,color=R,ls='--');a.set(ylim=(0,1))
aa[0].plot([0,16],[0,1]);aa[0].set(xlabel='Ramp count',ylabel='Full-scale fraction');aa[1].step([1,2,3,4,5],[.5,.75,.625,.6875,.6875],where='post');aa[1].set(xticks=range(1,5),xlabel='SAR decision');save('adc')
axes('Mean signal (DN)','Variance (DN²)');x=np.logspace(-1,4,100);v=.5*x+2.25;a.loglog(x,v+(.02*x)**2,label='Single frame, 2% PRNU');a.loglog(x,v,ls='--',label='Pair difference / 2 (variance)');a.legend();save('ptc')
frame(5)
for i,name in enumerate(['Front side','Back side','Stacked','Two-layer pixel']):
 x=i*2.5;lab(x+1.19,4.72,name,size=8.7);arr(x+1.2,4.45,x+1.2,3.89,Y)
 layers=[['Wiring','PD + MOS','Bulk'],['PD + MOS','Wiring','Support'],['PD + MOS','Wiring','Logic'],['PD + TX','Pixel MOS','Logic']][i]
 box(x,3.49,2.36,.35,c=Y)
 for j,l in enumerate(layers):box(x,2.37-j*1.13,2.36,1.07,l,T if 'PD' in l else D if l in ('Logic','Pixel MOS') else L,'white' if 'PD' in l or l in ('Logic','Pixel MOS') else D,8.6)
save('stack')
axes('Pixel offset','Response');x=np.arange(-3,4);a.bar(x,[0,0,.08,.84,.08,0,0],color=T);a.plot(x,x==0,'o',mfc='none',mec=R,label='Unmixed');a.legend();save('cross')
frame(3.85)
for j,name in enumerate(['Column','2 × 2 block','Site']):
 x=.16+3.35*j;lab(x+1.43,3.56,name)
 for i in range(6):
  for k in range(6):
   box(x+i*.48,.2+k*.48,.45,.45)
   if j==2 or (j==1 and i%2==k%2==0) or (j==0 and k==0):dot(x+i*.48+.22,.42+k*.48,T)
save('bonds')
axes('Time (ms)','Data queued (GB)');x=np.linspace(0,500,100)
for v in [0,4,8]:a.plot(x,(10.5-v)*x/1000,label=f'{v} GB/s out')
a.axhline(1,c=D,ls=':');a.set_ylim(0,1.6);a.legend(loc='lower right');save('buffer')
frame(4.6);box(.12,2.65,1.25,.77,'PPD',B,'white');line([1.37,1.78],[3.03]*2);switch(2.33,3.03,'TX');line([2.88,6.18],[3.03]*2);dot(4,3.03);lab(4,3.5,'FD');switch(6.73,3.03,'gain');line([7.28,8.4],[3.03]*2);line([4,4],[3.03,1.72]);line([8.4,8.4],[3.03,1.72])
for x,s in [(4,'Cₕ'),(8.4,'Cₓ')]:
 for y in [1.72,1.53]:line([x-.52,x+.52],[y,y])
 lab(x+.93,1.61,s);line([x,x],[1.53,.69]);line([x-.39,x+.39],[.69,.69])
arr(3.94,2.53,1.9,1.48);lab(1.45,1.14,'to SF');lab(6.24,.28,'fixed reference');save('dcg')
def ledger(n,heads,rows):
 frame(.78*(len(rows)+1))
 for j,row in enumerate([heads]+rows):
  for i,txt in enumerate(row):
   box(i*10/len(heads),.78*(len(rows)-j),10/len(heads)-.04,.735,txt,D if j==0 else T if txt.startswith('save') else L if j%2 else '#EFF4F6','white' if j==0 or txt.startswith('save') else D,8.6)
 save(n)
ledger('dualread',['Action','Gain switch','PPD','Observation'],[['Reset pair','closed','N','save low ref.'],['Isolate FD','open','N','save high ref.'],['Transfer','open','empty','save high signal'],['Redistribute','closed','empty','save low signal'],['Clear','closed','empty','end']])
frame(4)
for j,(u,v) in enumerate([(.34,0),(1,.39),(1,1)]):
 x=.15+3.33*j
 box(x,.48,1,1.83*u,c=T);box(x+1.14,.48,1.81,1.83*v,c=B)
 line([x,x,x+1,x+1,x+1.14,x+1.14,x+2.95,x+2.95],[2.91,.48,.48,2.35,2.35,.48,.48,2.91])
 lab(x+.52,.18,'PD',size=8);lab(x+2,.18,'store',size=8);lab(x+1.5,3.65,['Below spill','Retained excess','At capacity'][j])
 if j>0:arr(x+.37,2.71,x+1.88,2.71)
save('lofic')
ledger('loseq', ['Step', 'In diode', 'FD + store', 'Reading'], [
 ['End exposure', '7,000', '1,000 + 34,000', 'save FD level'],
 ['First TX', '3,000', '5,000 + 34,000', 'save FD level'],
 ['Open SG', '3,000', '39,000', '—'],
 ['Second TX', '0', '42,000', 'save total'],
 ['Reset', '0', '0', 'save baseline']
])
axes('Collected electrons','SNR (dB)')
for lo,hi,r,s in [(1,735,.96,'High'),(735,7000,2.85,'Middle'),(7000,130000,53.3,'Low'),(735,7000,53.3,'Early switch')]:
 x=np.geomspace(lo,hi,150);a.semilogx(x,20*np.log10(x/np.sqrt(x+r*r)),label=s,ls='--' if lo==735 and hi==7000 and r>10 else '-')
a.legend();save('seam')
axes('Signal relative to long-exposure saturation','SNR (dB)')
for t,s in [(1,'Long'),(64,'Short')]:
 x=np.geomspace(.001,t,120);n=x*32000/t;a.semilogx(x,20*np.log10(n/np.sqrt(n+4)),label=s)
a.axvline(1,c=D,lw=.9,ls=':');a.legend();save('hdr')
axes('Start phase (ms)','Mean relative to peak');x=np.linspace(0,5,1001)
for t in [.1,1,10]:a.plot(x,((x[:,None]+np.arange(1000)*t/1000)%5<.2).mean(axis=1),label=str(t)+' ms')
a.legend();save('flicker')
frame(4.4)
for i,title in enumerate(['Rolling','Global reset','Global']):
 x=i*3.34+.12;lab(x+1.5,4,title)
 for k in range(12):
  s=k*.14 if i==0 else 0
  box(x+s,3.35-.22*k,1.25+(k*.14 if i==1 else 0),.15,c=T)
 arr(x,.63,x+3,.63,D);lab(x+1.4,.24,'time')
save('shutter')
def chain(n,rows):
 frame(len(rows)*1.8)
 for j,(s,txts,split) in enumerate(rows):
  y=1.8*(len(rows)-1-j);w=10/len(txts);lab(5,y+1.48,s,T,9)
  for i,txt in enumerate(txts):
   box(i*w+.06,y+.11,w-.5,.9,txt,L if i<split else D,D if i<split else 'white',7.8)
   if i+1<len(txts):arr((i+1)*w-.46,y+.56,(i+1)*w+.12,y+.56)
  if 0<split<len(txts):line([split*w-.19]*2,[y,y+1.12],R,1,ls=':')
 save(n)
chain('global',[('Charge memory',['PPD','Shielded well','FD + CDS','ADC'],2),('Voltage memory',['PPD','FD + SF','Hold R, S','ADC'],3)])
axes('Sensor position relative to crossing (µm)','R minus L (pixels)',2.7)
z=np.linspace(-55,55,111)
for slope,tone in [(.12,T),(.06,B)]:
 a.plot(z,-z*slope/4,color=tone,label=f'Slope separation {slope:.2f}')
 x=-.6*4/slope
 a.plot([x,x],[-1.7,.6],ls=':',color=tone,lw=1.1)
 a.scatter([x],[.6],color=tone,zorder=5)
a.axhline(.6,color=R,lw=1,ls='--')
a.set(xlim=(-55,55),ylim=(-1.7,1.7),xticks=np.arange(-50,51,10),yticks=np.arange(-1.5,1.6,.3))
a.legend(loc='lower left',fontsize=8,frameon=True)
save('focus')

chain('design',[('Below spill  /  paired phase measurements',['Left + right','Sequential TX','Small FD','Two values'],2),('Above spill  /  intensity only',['Both halves','Shared store','Combined FD','One estimate'],2),('Readout  /  local storage precedes row scan',['Buffer','Hold levels','Tile ADC','Calibrate'],2)])
frame(5.4)
line([.2,9.7],[2.53,2.53],B,.9,ls=':');line([4,4],[.35,4.8],D,4);line([9.4,9.4],[.15,4.75]);line([8,8],[.3,4.78],B,1,ls='--')
for y,c in [(3.8,T),(1.83,R)]:
 for q in [.8,2.55,4.5]:line([.4,4,9.4],[y,q,2.53-(y-2.53)*1.5],c,1)
 dot(.4,y,c)
for x,s in [(.8,'object'),(4,'lens'),(7.65,'defocus'),(9.41,'image')]:lab(x,5.1,s)
save('rays')
axes('Distance behind subject (m)','Blur diameter (mm)',3.1);x=np.linspace(0,10,200)
for i,(f,n) in enumerate([(50,1.8),(85,1.8),(135,1.8),(50,1.2),(85,1.2)]):
 a.plot(x,.05*f/n*x/(x+.021*f),label=f'{f} / {n}',ls='-' if i<3 else '--')
a.legend(ncol=3,loc='lower center',bbox_to_anchor=(.5,1.01));save('defocus')
f,aa=plt.subplots(1,2,figsize=(5.4,2.32),gridspec_kw={'wspace':.36})
x=np.linspace(-4,4,520);aa[0].imshow(airy(np.hypot(x[:,None],x)*np.pi)**.25,cmap='inferno');aa[0].axis('off')
a=aa[1];x=np.linspace(0,4,500);a.semilogy(x,airy(x*np.pi));a.set(xlabel='Radius / (λN)',ylim=(1e-5,1.1));a.axvline(1.22,c=R,ls=':',lw=1);save('airy')
frame(3)
for i,v in enumerate([.1,.5,.9]):
 x=1.67+i*3.33
 for dx,c in [(-v,T),(v,R)]:a.add_patch(pa.Circle((x+dx*.83,1.7),.83,color=c,alpha=.6))
 lab(x,.33,f'u = {v}   /   {lens(v):.2f}',size=8.5)
save('overlap')
axes('Spatial frequency (cycles/mm)','Modulation transfer');x=np.linspace(0,250,501);v=lens(x*.00055*8)
for m,s in [(v,'Lens'),(np.sinc(x*.003),'Pixel'),(v*np.sinc(x*.003),'Together'),(v*np.sinc(x*.003)*np.sinc(x*.002),'With motion')]:a.plot(x,m,label=s)
a.axvline(1/.006,c=D,ls=':');a.legend();save('combined')
axes('Position (µm)','Relative signal');x=np.linspace(0,30,401)
for v in [.16,.09]:a.plot(x,np.cos(2*np.pi*x*v),label='%d cycles/mm'%round(v*1000))
x=np.arange(0,31,4);a.scatter(x,np.cos(2*np.pi*x*.16),s=18,c=D,zorder=5);a.legend(ncol=2,loc='lower center',bbox_to_anchor=(.5,1));save('alias')
axes('Spatial frequency (cycles/mm)','Modulation transfer')
for i,p in enumerate([6,4.4,3,2.83]):
 y=v= lens(.0044*(x:=np.linspace(0,500/p,250)))*np.sinc(x*p*.001);a.plot(x,y,label=f'{p} µm',ls=['-','-','--',':'][i]);a.scatter(x[-1],y[-1],c=[T,R,B,Y][i],s=16)
a.legend();save('grids')
f,a=plt.subplots(figsize=(5.2,3.55));a.set_aspect('equal')
for i,(w,h) in enumerate([(53.4,40),(43.8,32.9),(36,24),(23.5,15.6),(17.3,13),(13.2,8.8),(6.2,4.6)]):
 a.add_patch(pa.Rectangle((0,0),w,h,facecolor=[D,B,T,'#6DC8BC','#AFDBDD',Y,R][i]))
 lab(w/2,h-(h-[32.9,24,15.6,13,8.8,4.6,0][i])/2,str(w)+' mm' if i<6 else '6.2','white' if i<3 or i==6 else D,7 if i==3 else 8.2)
a.set(xlim=(0,54),ylim=(0,40),xlabel='Width (mm)',ylabel='Height (mm)');save('formats')
frame(4.2)
for j,s in enumerate(['Bayer','Grouped','Four offsets']):
 lab(j*3.34+1.55,3.84,s)
 for x in range(4):
  for y in range(4):
   k=2 if j==1 else 1
   box(j*3.34+x*.76,.36+y*.76,.712,.712,c=[B,T,R][(x//k)%2+(y//k)%2])
   if j==2 and x in [1,2] and y in [1,2]:lab(j*3.34+x*.76+.35,.71+y*.76,str(2*(y-1)+x),'white')
save('cfa')
axes('Mean electrons per short exposure','Signal / rms noise');x=np.geomspace(.1,1000,200)
for v,s in [(1,'One long exposure'),(8,'Eight short exposures')]:a.loglog(x,8*x/np.sqrt(8*x+v*4),label=s)
a.legend();save('burst')
f,aa=plt.subplots(1,3,figsize=(5.2,1.95),gridspec_kw={'wspace':.48})
y,x=np.indices((128,80));d=(x-40-.12*(y-64))/np.hypot(1,.12);im=gaussian_filter((d>0).astype(float),1.1);aa[0].imshow(im,cmap='gray');aa[0].axis('off')
bins=np.arange(-15,15.25,.25);es=np.histogram(d,bins,weights=im)[0]/np.histogram(d,bins)[0];aa[1].plot(bins[:-1]+.125,es);aa[1].set(xlim=(-6,6),xlabel='Distance (px)');mtf=abs(np.fft.rfft(np.gradient(es)));aa[2].plot(np.fft.rfftfreq(len(es),.25),mtf/mtf[0]);aa[2].set(xlim=(0,.5),xlabel='Cycles/px')
for a,s in zip(aa,['Target','Edge profile','MTF']):a.set_title(s,fontsize=9)
save('edge')
axes('Die area (mm²)','Expected count per wafer');x=np.linspace(250,2100,250);n=np.pi*300**2/(4*x)-np.pi*300/np.sqrt(2*x)
for v in [0,.05,.12]:a.plot(x,n*np.exp(-v*x/100),label='Gross' if not v else f'{v} defects/cm²')
a.legend();save('yield')
chain('eventc',[('Photoreceptor and contrast measurement',['Diode','Log stage','Δ from ref.','ON / OFF'],4),('One event  /  update local state and transmit',['Request','Arbitrate','ID + polarity','Update ref.'],1)])
f,aa=plt.subplots(2,1,figsize=(5,2.7),sharex=True,gridspec_kw={'height_ratios':[2,1]})
t=np.linspace(0,10,1001);v=np.sin(1.1*t)*.74+np.sin(2*t)*.2;ref=0;rr=[]
for i,u in enumerate(v):
 if abs(u-ref)>.2:
  s=np.sign(u-ref);ref+=s*.2;aa[1].vlines(t[i],0,s,color=T if s>0 else R)
 rr.append(ref)
aa[0].plot(t,v);aa[0].plot(t,rr);aa[0].set_ylabel('Log signal');aa[1].set(xlabel='Time (ms)',ylabel='Event',yticks=[-1,1]);save('events')
from scipy.stats import poisson,norm
axes('Readout (electron units)','Probability density');x=np.linspace(-1,4.5,700)
for sd in [.15,.48]:a.plot(x,sum(poisson.pmf(k,.7)*norm.pdf(x,k,sd) for k in range(9)),label='σ = '+str(sd))
a.legend();save('peaks')
axes('Mean detections per bin','Occupied fraction');x=np.linspace(0,5,300);a.plot(x,1-np.exp(-x));a.plot(x,x,ls='--');a.set_ylim(0,1.07);save('occupancy')
axes('Absorption length (µm)','Incident fraction in slab');x=np.geomspace(.05,60,250)
for i,(l,h) in enumerate([(0,.5),(.5,2),(2,10)]):a.semilogx(x,np.exp(-l/x)-np.exp(-h/x),color=[B,T,R][i],label=f'{l} – {h} µm')
a.legend();save('spectra')
axes('Focal length (mm)','Exposure limit (ms)');x=np.geomspace(20,800)
for v in [.02,.1,.2]:a.loglog(x,6/(v*x),label=f'{v} rad/s')
a.legend();save('motion')
axes('Readout path','Circuit floor (electrons rms)');a.semilogy(range(3),[.96,2.85,53.3],'o',label='Early design assumptions');a.semilogy(range(3),[.28/.16,1.39/.16,.75/.01],'s',label='From voltage measurements');a.set_xticks([0,1,2],['High','Middle','Low']);a.legend();save('paper')
frame(5.5)
box(.05,2.65,1.04,.77,'PPD',B,'white')
line([1.09,1.47],[3.03]*2)
for x,s in [(2.02,'TX'),(4.98,'SG'),(8.18,'RST')]:switch(x,3.03,s)
line([2.57,4.43],[3.03]*2);line([5.53,7.63],[3.03]*2);line([8.73,9.6],[3.03]*2);lab(9.42,3.47,'supply',size=8)
for x,s in [(3.55,'FD'),(6.6,'store')]:
 dot(x,3.03);line([x,x],[3.03,1.59]);lab(x+.53,2.47,s,size=8)
 for y in [1.59,1.4]:line([x-.48,x+.48],[y,y])
 line([x,x],[1.4,.74]);line([x-.34,x+.34],[.74,.74])
lab(3.55,.32,'sense capacitance');lab(6.6,.32,'extra capacitance');arr(3.55,3.03,3.55,4.67);lab(3.55,5,'SF input');arr(.5,2.2,2.77,2.2);lab(1.55,1.79,'spill path',R,8)
save('five')
frame(4.7)
lab(4.4,4.32,'Long integration')
box(.32,3.52,7.88,.45,c=T)
box(.32,2.66,5.48,.54,'FD in reset',L);box(5.8,2.66,2.18,.54,'Short interval',B,'white',8)
for x,y,txt in [(7.98,1.91,'Save FD level'),(8.2,1.22,'Transfer PPD and save'),(9.55,.52,'Later reset reference')]:
 line([x,x],[y,3.97],R,.9,ls=':')
 line([x-2,x],[y,y],R,1)
 lab(x-4.25,y,txt,size=8.3)
save('twohold')
# A matched patch, for Chapter 23
from scipy.ndimage import map_coordinates
S=768
d=.4
y,x=np.indices((S,S))*d
target=.5+.42*np.cos(2*np.pi*(.014*x+.00044*x*x+.8*np.sin(.04*y)))
target[(x-90)**2+(y-150)**2<44**2]=.88
target[(x-90)**2+(y-150)**2<31**2]=.16
freq=np.fft.fftfreq(S,d)
fx,fy=np.meshgrid(freq,freq)
f,axs=plt.subplots(2,2,figsize=(4.6,3.45),gridspec_kw={'wspace':.13,'hspace':.28})
for j,p in enumerate([6,3]):
 for k,N in enumerate([4,11]):
  a=axs[j,k];H=lens(.55*N*np.hypot(fx,fy))*np.sinc(p*fx)*np.sinc(p*fy)
  centers=np.arange(p/2,d*S-p/2,p)/d
  out=map_coordinates(np.fft.ifft2(H*np.fft.fft2(target)).real,np.meshgrid(centers,centers,indexing='ij'),order=1)
  a.imshow(out[int(len(out)*.25):int(len(out)*.75)],vmin=0,vmax=1,cmap='gray',interpolation='nearest')
  a.set_title(f'{p} µm     f/{N}',fontsize=9,pad=3);a.axis('off')
save('tiles')

# Same two rows of light, after one vertical CCD shift or one CMOS selection
frame(5.65)
for j,s in enumerate(['CCD','CMOS active pixels']):
 x0=1.24+4.96*j
 lab(x0+1.18,5.3,s,T,10,weight='bold')
 for i,(top,lower) in enumerate(zip([7,60,25],[12,900,40])):
  x=x0+1.18*i
  if j==0:
   box(x-.55,3.88,1.1,.77,'','#f0f4f4')
   box(x-.55,2.74,1.1,.77,str(top))
   box(x-.55,1.47,1.1,.83,str(lower),'#fce2ce')
   arr(x,4.19,x,3.52,B);arr(x,2.72,x,2.3,B)
   arr(x-.36,1.29,x-.92,1.29)
  else:
   box(x-.55,3.88,1.1,.77,str(top))
   box(x-.55,2.74,1.1,.77,str(lower),'#fce2ce')
   arr(x,2.72,x,1.6,T)
   box(x-.54,.88,1.08,.71,['0.60','45','2.0'][i],T,'white',8.8)
box(.04,1.04,.44,.5,'',R)
lab(2.25,.61,'Register shifts left to output',R,8.3)
lab(7.39,.47,'Three column readings (mV)',T,8.3)
lab(7.39,3.67,'Selected row',R,6.3)
line([4.83,4.83],[.23,5.48],L)
save('readpaths')

frame(4.4)
lab(5,4,'Phase of the contribution from each strip',D,10,weight='bold')
for i in range(10):
 x=.77+i*.94;y=2.68
 col=[T,R,B,'#825498','#835910'][i%5]
 box(x-.46,y-.66,.92,1.32,'',L if i<5 else '#f6e9d8')
 t=i*np.pi/5
 a.arrow(x-.30*np.cos(t),y-.30*np.sin(t),.60*np.cos(t),.60*np.sin(t),
         width=.033,head_width=.17,head_length=.14,color=col,length_includes_head=True)
 lab(x,1.68,'ABCDE'[i%5],col,9,weight='bold')
line([5,5],[1.42,3.52],D,.8)
a.annotate('',(.77,.98),(5.47,.98),arrowprops=dict(arrowstyle='<->',color=T,lw=1.3))
lab(3.12,.49,'Half the slit width',T,8.6)
lab(7.69,.75,'A cancels A, B cancels B, …',D,8.4)
save('slitpair')
