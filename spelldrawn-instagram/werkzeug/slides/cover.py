import numpy as np, random, math
from PIL import Image, ImageDraw, ImageFilter
H='/home/user/Risk-of-Bonk/spelldrawn-instagram/highlights/'
A=np.stack([np.asarray(Image.open(H+n+'.jpg').convert('RGB')).astype(np.float32) for n in('coop','mages','news','spells','worlds')])
med=np.median(A,0);mi=A[A.sum(-1).argmin(0),np.arange(1920)[:,None],np.arange(1080)]
Y,X=np.mgrid[0:1920,0:1080];r=np.hypot(X-540,Y-960);ri=r.astype(int)
# Verlauf innen aus den dunkelsten Pixeln je Abstand, aussen das Original
prof=np.zeros((330,3))
for i in range(200,330):
    p=mi[ri==i];s=p.sum(1);prof[i]=p[s<=np.percentile(s,20)].mean(0)
f=[np.polyfit(np.arange(255,318),prof[255:318,c],1) for c in range(3)]
c0=np.array([64,32,122.])
u=np.clip(r/300,0,1)[...,None];e=np.stack([np.polyval(f[c],300) for c in range(3)])
innen=c0*(1-u**2)+e*u**2
w=np.clip((r-295)/20,0,1)[...,None];bg=innen*(1-w)+med*w
S=2
def maske(pfade,zu):
    im=Image.new('L',(1080*S,1920*S));d=ImageDraw.Draw(im)
    for P,wf in pfade:
        L=[0];[L.append(L[-1]+math.dist(P[i],P[i+1])) for i in range(len(P)-1)]
        n=int(L[-1]*2)
        for k in range(n+1):
            s=L[-1]*k/n;i=max(0,min(len(P)-2,next((j for j in range(len(P)-1) if s<=L[j+1]),len(P)-2)));t=(s-L[i])/(L[i+1]-L[i])
            x=P[i][0]+(P[i+1][0]-P[i][0])*t;y=P[i][1]+(P[i+1][1]-P[i][1])*t;q=wf(k/n)*zu/2
            d.ellipse([(x-q)*S,(y-q)*S,(x+q)*S,(y+q)*S],fill=255)
    return im
bl=lambda im,s:np.asarray(im.filter(ImageFilter.GaussianBlur(s*S)).resize((1080,1920),Image.BOX)).astype(np.float32)/255
wT=lambda u:8+15*math.sin(math.pi*min(1,.22+u*.78))**1.0
tri=[(698,1090),(382,1090),(540,812),(698,1090)]
aus=[([(540,905),(540,1002)],lambda u:22-11*u),([(540,1048),(540,1049)],lambda u:21)]
P=[(tri,wT)]+aus
kern,rand,weit=bl(maske(P,1),2.2),bl(maske(P,1.75),6),bl(maske(P,2.2),30)
weit2=bl(maske(P,3),70)
img=bg/255
def add(im,m,c,a):return 1-(1-im)*(1-m[...,None]*np.array(c)*a)
def ueber(im,m,c,a=1):m=(m*a)[...,None];return im*(1-m)+np.array(c)*m
img=ueber(img,np.clip(weit2,0,1),(.72,.36,.42),.5);img=ueber(img,np.clip(weit*1.25,0,1),(.90,.58,.26),.85)
# Stern an der Federspitze
sx,sy=tri[-1];dx,dy=np.abs(X-sx),np.abs(Y-sy);R=np.hypot(dx,dy)
img=ueber(img,np.clip(1-R/72,0,1)**.8,(1,.76,.45),.75)
img=ueber(img,np.clip(rand*1.2,0,1),(1,.84,.42));img=ueber(img,np.clip(kern*1.25,0,1),(1,.995,.94))
def strahl(a,b,l,b0):t=np.clip(1-a/l,0,1);q=b0*t**1.2+.35;return np.exp(-(b/q)**2)*np.clip(t*3,0,1)
img=ueber(img,np.maximum(strahl(dx,dy,86,6),strahl(dy,dx,66,6)),(1,1,.97))
random.seed(9)
for _ in range(34):
    a=random.uniform(0,6.28);q=random.uniform(60,300);x,y=540+math.cos(a)*q,970+math.sin(a)*q*.9;g=random.choice((1.2,1.5,2,3));m=np.clip(g+.7-np.hypot(X-x,Y-y),0,1);img=ueber(img,m,(1,.88,.62),random.uniform(.4,.9))
out=(np.clip(img,0,1)*255+np.random.default_rng(1).uniform(0,1,img.shape)).clip(0,255).astype(np.uint8)
Image.fromarray(out).save(H+'disclaimer.jpg',quality=95,subsampling=0)
