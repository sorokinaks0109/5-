"""Кисть с пятью пальцами. Все размеры в осях кисти: h к пальцам, c к указательному, n куда смотрит ладонь."""
from skimage.measure import marching_cubes
FP=dict(Index=((.058,.0205,0),(.0250,.0172,.0125),.0070),Middle=((.060,.0068,-.0008),(.0272,.0186,.0130),.0072),Ring=((.0575,-.0070,-.0004),(.0256,.0174,.0125),.0069),Pinky=((.0520,-.0198,.0006),(.0205,.0138,.0108),.0061))
FN=('Index','Middle','Ring','Pinky');VEER=dict(Index=4,Middle=0,Ring=-4,Pinky=-9)
CMC=np.array((.020,.0165,.008));TL=(.0235,.0185,.0135)
def cepi(ug,thumb):
    """ug: {палец:(a1,a2,a3)} сгиб в градусах; thumb: (3 направления). Возвращает точки суставов"""
    J={}
    for f in FN:
        b,L,r=FP[f];v=math.radians(VEER[f])*max(0,1-ug[f][0]/60);d0=np.array((math.cos(v),math.sin(v),0.));p=np.array(b,float);a=0;P_=[p]
        for l,q in zip(L,ug[f]):a+=math.radians(q);p=p+l*(d0*math.cos(a)+np.array((0,0,1.))*math.sin(a));P_.append(p)
        J[f]=P_
    p=CMC.copy();P_=[p]
    for l,d in zip(TL,thumb):d=np.array(d,float);p=p+l*d/np.linalg.norm(d);P_.append(p)
    J['Thumb']=P_;return J
BOL0=((.72,.52,.42),(.86,.40,.30),(.93,.30,.22))      # свободно
BOLO=((.45,.35,.85),(.70,.12,.70),(.90,.05,.42))      # раскрыт перед захватом
BOLX=((.34,.24,.92),(.78,-.02,.62),(.99,-.10,.02))    # обхват рукоятки
RH=(.0535,.0190);SM=.245;SX=.76                                       # середина рукоятки: вдоль h и по n
def ruchka(p):
    """расстояние до рукоятки (скруглённый прямоугольник, вдоль c бесконечный)"""
    q=np.abs(np.array((p[0]-RH[0],p[2]-RH[1])))-np.array((.0158-.0065,.0082-.0065));return np.linalg.norm(np.maximum(q,0))+min(max(q),0)-.0065
def obhvat():
    """каждый сустав сгибается, пока фаланга не ляжет на рукоятку"""
    ug={}
    for f in FN:
        r=FP[f][2]*.86;a=[0.,0.,0.]
        for k in range(3):
            lim=(85,105,75)[k]
            while a[k]<lim:
                a[k]+=1;P_=cepi({**{g:(0,0,0) for g in FN},f:tuple(a)},BOL0)[f]
                if min(ruchka(P_[k]+(P_[k+1]-P_[k])*u)-r for u in np.linspace(.35,1,8))<0:a[k]-=1;break
        ug[f]=tuple(a)
    return ug
def _kaps(G,a,b,ra,rb):
    ab=b-a;t=np.clip(((G-a)@ab)/(ab@ab),0,1);return np.linalg.norm(G-a-t[...,None]*ab,axis=-1)-(ra+(rb-ra)*t)
def _sm(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def forma(J,vox=.00115):
    A_=np.concatenate([np.array(q) for q in J.values()]);lo=np.minimum(A_.min(0),(-.014,-.024,-.016))-.012;hi=np.maximum(A_.max(0),(.06,.024,.016))+.012
    n=np.ceil((hi-lo)/vox).astype(int);g=np.stack(np.meshgrid(*[lo[i]+vox*np.arange(n[i]) for i in(0,1,2)],indexing='ij'),-1).astype(np.float32)
    pt=lambda *q:np.array(q,np.float32)
    D=_sm(_kaps(g,pt(-.014,.0075,0),pt(.018,.0085,0),.0128,.0125),_kaps(g,pt(-.014,-.0075,0),pt(.018,-.0085,0),.0128,.0125),.006)
    for f in FN:
        b=np.array(FP[f][0],np.float32);D=_sm(D,_kaps(g,pt(.016,b[1]*.55,.0005),b+pt(-.003,0,.001),.0125,.0092),.008)
    D=_sm(D,_kaps(g,pt(.012,-.0125,.0035),pt(.040,-.0165,.0035),.0105,.0085),.008)      # возвышение мизинца
    T=[q.astype(np.float32) for q in J['Thumb']]
    t=_sm(_sm(_kaps(g,T[0],T[1],.0112,.0088),_kaps(g,T[1],T[2],.0084,.0076),.003),_kaps(g,T[2],T[3],.0078,.0066),.003);D=_sm(D,t,.0085)
    for f in FN:
        P_=[q.astype(np.float32) for q in J[f]];r=FP[f][2]
        e=_sm(_kaps(g,P_[1],P_[2],r*.99,r*.93),_kaps(g,P_[2],P_[3],r*.93,r*.84),.0016);osn=_kaps(g,P_[0],P_[1],r*1.12,r*.99)
        D=_sm(D,osn,.0042);D=np.minimum(D,_sm(osn,e,.0016)) if 1 else D
    v,fc,_,_=marching_cubes(D,0,spacing=(vox,)*3);v=v+lo
    # сглаживание
    n_=len(v);E_=np.concatenate([fc[:,[0,1]],fc[:,[1,2]],fc[:,[2,0]]]);E_=np.concatenate([E_,E_[:,::-1]]);dg=np.bincount(E_[:,0],minlength=n_)[:,None]
    for _ in range(3):
        s=np.stack([np.bincount(E_[:,0],weights=v[E_[:,1],i],minlength=n_) for i in(0,1,2)],1)/dg;v=v+.5*(s-v)
    # румянец у суставов и кончиков
    k=np.zeros(n_)
    for f,P_ in J.items():
        for q,w_,z in((P_[1],.45,.007),(P_[2],.35,.006),(P_[3],1.,.010)):k=np.maximum(k,w_*np.exp(-(np.linalg.norm(v-q,axis=1)/z)**2))
    return v,fc[:,::-1],k
