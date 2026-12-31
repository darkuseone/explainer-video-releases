# l2m33 «Пешком до Гирана» — forty minutes on foot because there is no money for the gatekeeper. No generated pictures: PC footage + the phone recordings. Engine: ../../l2m30/b/kit4.py.
# usage: python3 r.py <f0> <f1> <out.mkv> | still <prefix> <t..> | sheet <out.jpg> <t0> <t1> <step> | cover <out.png>
import os,sys
B=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,os.path.abspath(B+'../../l2m30/b'))
from kit4 import *
import kit
S=B+'shots/'; M_=json.load(open(S+'meta.json')); R.SHD.insert(0,S); R.META.update(M_); META.update(M_)
KEY={'сорок','пешком','гирана','телепорт','гном','глудине','копейки','глудин','гиран','где','адену','нет','добегу','глудио','дион','мобы','удара','кустам','скал','вброд','орки','бежишь','ворота','добежал','ждём','телефоне','лететь','месте','ворота','бегу','забег'}
# ---------- the route on the world map of the phone recording (pixels of the 2000x920 frame) ----------
GL,GO,DI,GI=(322,676),(608,556),(764,654),(1042,652)
_p=np.array([GL,(372,636),(420,612),(470,588),(530,592),(575,580),GO,(648,575),(676,602),(700,640),(735,660),DI,(800,640),(845,612),(890,622),(930,612),(968,622),(1000,650),GI],np.float32)
_u=np.r_[0,np.cumsum(np.hypot(*np.diff(_p,axis=0).T))]; _n=np.linspace(0,_u[-1],600); RT=np.stack([np.convolve(np.pad(np.interp(_n,_u,_p[:,k]),12,'edge'),np.ones(25)/25,'valid') for k in (0,1)],1)
QGO,QDI=[int(np.argmin(np.hypot(*(RT-np.array(p)).T)))/599 for p in (GO,DI)]
def rat(q): return RT[int(round(min(1,max(0,q))*599))]
def wmap(t,cx,s,q=0.0,run=False,cy=665,y=900,names=()):
    """the recording itself as the background; cx = map x in the middle, s = scale, q = how much of the route is done"""
    a=np.asarray(mob('p_map',0,0.4)); X0,Y0=W/2-cx*s,y-cy*s; f=cv2.warpAffine(a,np.array([[s,0,X0],[0,s,Y0]],np.float32),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); f=cv2.addWeighted(f,1.6,cv2.GaussianBlur(f,(0,0),1.2*s),-0.6,0)
    p=RT[:max(2,int(q*600))]*s+np.array([X0,Y0]); P_=[np.int32(p*8)]
    if q>0.004:
        g=cv2.GaussianBlur(cv2.polylines(np.zeros((H//4,W//4),np.uint8),[np.int32(p*2)],False,255,7,cv2.LINE_AA,3),(0,0),7); f=np.clip(f.astype(np.float32)+cv2.resize(g,(W,H))[...,None]/255*np.array((150,70,12),np.float32),0,255).astype(np.uint8)
        cv2.polylines(f,P_,False,(24,12,4),24,cv2.LINE_AA,3); cv2.polylines(f,P_,False,AMB,14,cv2.LINE_AA,3)
        if run: x,yy=[int(v) for v in p[-1]]; r=22+4*math.sin(t*16); cv2.circle(f,(x,yy),int(r+12),(24,12,4),-1,cv2.LINE_AA); cv2.circle(f,(x,yy),int(r+6),(255,240,214),-1,cv2.LINE_AA); cv2.circle(f,(x,yy),int(r-4),AMB,-1,cv2.LINE_AA)
    b0=min(H,Y0+787*s); k=(np.clip((b0-np.arange(H))/110,0,1)*np.clip((np.arange(H)-Y0-4)/26,0,1))[:,None,None]; f=f*k+np.array((16,11,8),np.float32)*(1-k); b=Image.fromarray(f.astype(np.uint8)).convert('RGBA')
    for nm,(mx,my),t0 in names:
        if t>=t0: z=back((t-t0)/0.28); L=_plate2(nm); L=R.scaled(L,max(0.3,z)) if z<0.995 or z>1.005 else L; put(b,L,min(max(mx*s+X0,L.width/2+24),W-L.width/2-24),my*s+Y0-105,min(1,(t-t0)/0.1))
    return b
@functools.lru_cache(None)
def _plate2(s_):
    f=D.LORA(74); w_=int(f.getlength(s_))+84; P=Image.new('RGBA',(w_,150),(0,0,0,0)); d=ImageDraw.Draw(P); d.rounded_rectangle((3,3,w_-4,112),radius=22,fill=(20,12,7,236),outline=AMB+(255,),width=5); d.polygon(((w_/2-20,111),(w_/2+20,111),(w_/2,143)),fill=AMB+(255,)); d.text((w_/2,56),s_,font=f,fill=D.CAPC+(255,),anchor='mm'); return P
def sc():
    T=c; L=1400; LM=1480
    LOW=('dusk','dusk2','dusk3','dw_grass','dw_front','dw_up')                          # these clips had subtitles at 0.75-0.83 of the height: keep that band out of the frame
    def g(n,t,t0,t1,a=1,p=(1.0,0.5,0.5),q=(1.10,0.5,0.48),k=1.5,sp=1.0,**kw):
        if n in LOW: p,q=[(max(1.36,z*1.30),x,min(y,0.745-0.5/max(1.36,z*1.30))) for z,x,y in (p,q)]
        f,M=fm(seq(n,(t-t0)*sp,a),t,t0,t1,p,q,k,**kw); return f,M
    def a0(t): f,_=g('dusk2',t,0,T(7),20,(1.0,0.5,0.5),(1.22,0.5,0.45),2.7); b=to_img(f); sign(b,t,0.05,540,400,'40 МИНУТ','ПЕШКОМ',1.2); return b
    def a1(t): f,_=g('nb_town',t,T(7),T(14),1,(1.0,0.5,0.5),(1.3,0.74,0.40),1.7,0.8); b=to_img(f); chat(b,t,((T(7)+0.1,'',(255,150,90),'Телепорт в Гиран'),(w(11)-0.05,'',(255,110,80),'Недостаточно аден.')),1130,50,rows=2); return b
    def a2(t): return to_img(digits(g('plain',t,T(14),T(18),14,(1.0,0.5,0.5),(1.15,0.6,0.5),0.22)[0],t,'2006'))
    def a3(t): f,M=g('nb_town',t,T(18),T(23),14,(1.25,0.5,0.62),(1.0,0.5,0.5),1.7,0.7); b=to_img(f); plate(b,M,0.525,0.262,'Gnomich','',34); return b
    def a4(t):
        f,_=g('dw_back',t,T(23),T(27),6,(1.0,0.5,0.5),(1.5,0.35,0.62),1.35); b=to_img(f); sign(b,t,w(25)-0.05,540,400,'АДЕНА','3',1.25); return b
    def a5(t): return to_img(g('giran',t,T(27),T(32),8,(1.35,0.5,0.62),(1.0,0.5,0.5),1.6)[0])
    def a6(t):                                                # hold: the map, Gludin, then the camera pulls back to show how far Giran is
        u=ease((t-(w(38)-0.05))/0.75); s=lerp(3.5,1.28,u); cx=lerp(352,684,u); q=ease((t-w(39))/(w(42)-w(39)+0.25)); return wmap(t,cx,s,q if t>w(39) else 0,y=lerp(900,1090,u),names=(('Глудин',GL,w(36)-0.05),('Гиран',GI,w(39)+0.05)))
    def a7(t):
        f,_=g('nb_town',t,T(43),T(48),1,(1.5,0.80,0.36),(1.7,0.84,0.33),1.8,0.6); b=to_img(f); sign(b,t,w(46)-0.05,540,1120,'АДЕНЫ','НЕТ',1.25); return b
    def a8(t): f,M=g('dw_front',t,T(48),T(55),10,(1.0,0.5,0.55),(1.25,0.5,0.52),1.5,0.62); b=to_img(f); chat(b,t,((w(52)-0.1,'Gnomich',(255,206,150),'да ладно, добегу',26),),1180,52,rows=1); return b
    def a9(t): return to_img(g('nb_field',t,T(55),T(57),1,(1.0,0.5,0.5),(1.12,0.5,0.45),2.0)[0])
    def a10(t):
        q=np.interp(t,(T(57),w(58)+0.15,w(60)+0.15,T(61)),(0.02,QGO,QDI,min(1,QDI+0.03))); return wmap(t,float(rat(q-0.02)[0]),3.0,q,True,names=(('Глудио',GO,w(58)),('Дион',DI,w(60))))
    def a11(t): return to_img(g('dusk',t,T(61),T(63),208,(1.35,0.62,0.30),(1.6,0.78,0.26),3.2)[0])
    def a12(t):
        d=max(0,t-w(68)); f,_=g('dusk2',t,T(63),T(70),62,(1.25,0.5,0.45),(1.5,0.5,0.42),2.7,shake=0 if d<=0 else 16*math.exp(-d*7)); k=0.55*math.exp(-d*5) if d>0 else 0; f=f*(1-k)+np.array((0.55,0.03,0.01),np.float32)*k; return to_img(f)
    def a13(t): return to_img(g('dw_up',t,T(70),T(76),12,(1.0,0.5,0.5),(1.15,0.5,0.45),1.5)[0])
    def a14(t): return to_img(g('dw_grass',t,T(76),T(79),30,(1.15,0.5,0.45),(1.3,0.5,0.45),1.5)[0])
    def a15(t): return to_img(g('falls',t,T(79),T(81),40,(1.25,0.4,0.45),(1.1,0.6,0.45),1.4,1.6)[0])
    def a16(t): return to_img(g('dw_river',t,T(81),T(84),14,(1.0,0.5,0.5),(1.18,0.5,0.45),1.5,1.4)[0])
    def a17(t): f,_=g('dusk2',t,T(84),T(89),96,(1.7,0.28,0.38),(1.5,0.68,0.38),3.1); b=to_img(f); sign(b,t,w(88)-0.05,540,380,'ЗА ДИОНОМ','ОРКИ',1.2); return b
    def a18(t): u=(t-T(89))/(T(98)-T(89)); return to_img(g('dusk3',t,T(89),T(98),4,(1.0,0.5,0.5),(1.5,0.5,0.42),2.8,1.25,shake=3+6*u)[0])
    def a19(t): return to_img(g('nb_wall',t,T(98),T(101),1,(1.0,0.5,0.5),(1.35,0.75,0.22),1.75,0.85)[0])
    def a20(t): q=ease((t-T(101))/0.5); return to_img(flash(g('giran',t,T(101),T(103),40,(1.0,0.5,0.5),(1.25,0.45,0.6),1.7)[0],math.exp(-(t-T(101))*6)))
    CH=lambda : ((w(107)-0.1,'Drug_Vasya',(120,220,255),'Ты где?',20),(w(110)-0.1,'Drug_Vasya',(120,220,255),'Мы тебя в Глудине ждём',24))
    def a21(t): f,_=g('giran',t,T(103),T(110),60,(1.25,0.45,0.6),(1.4,0.42,0.62),1.35); b=to_img(f); chat(b,t,CH(),1120,50,rows=2,t0=T(103)+0.1); return b
    def a22(t): u=ease((t-(w(112)-0.12))/0.55); b=wmap(t,lerp(1000,352,u),lerp(3.0,2.6,u),1.0,names=(('Глудин',GL,w(113)-0.05),('Гиран',GI,0))); chat(b,t,CH(),1400,46,rows=2,t0=0); return b
    def a23(t): y=2006+int(round(20*ease((t-T(115))/(w(117)-T(115))))); f,_=g('dusk2',t,T(115),T(118),150,(1.0,0.5,0.5),(1.12,0.5,0.45),0.75); return to_img(digits(f*0.55,t,str(y)))
    MAP=lambda t: np.asarray(mob('p_map',0,0.4))
    def zoomed(a,z,x,y):
        h,w_=a.shape[:2]; X=min(max(x*w_,w_/2/z),w_-w_/2/z); Y=min(max(y*h,h/2/z),h-h/2/z); return cv2.warpAffine(a,np.array([[z,0,w_/2-z*X],[0,z,h/2-z*Y]],np.float32),(w_,h),flags=cv2.INTER_CUBIC)
    def a24(t): return out(ph('desk',t,T(118),T(126),MAP(t),(1.0,0.5,0.5),(1.045,0.5,0.45))[0])
    def a25(t): return out(ph('close',t,T(126),T(128),scr('p_tp',t-T(126),0.4),(1.0,0.5,0.5),(1.03,0.5,0.55))[0])
    def a26(t):                                                # the button, then the loading screen
        if t<w(129)+0.42: g_=ring(scr('p_tp',t-T(126),0.4),1070,240,(t-w(128))/0.35,120,62); return out(ph('close',t,T(128)-0.8,T(130),g_,(1.03,0.5,0.55),(1.25,0.52,0.48))[0])
        return out(ph('close',t,T(128),T(130),scr('p_load',(t-w(129)-0.42)*3,0.3),(1.12,0.5,0.52),(1.16,0.5,0.52))[0])
    def a27(t): return out(ph('right',t,T(130),T(135),scr('p_land',(t-T(130)),1.6),(1.0,0.5,0.5),(1.06,0.52,0.42))[0])
    def a28(t): return out(ph('side',t,T(135),T(141),scr('p_elf',t-T(135),6.0),(1.0,0.5,0.5),(1.05,0.5,0.42))[0])
    def a29(t): return out(ph('desk',t,T(141),v.AV0,scr('p_run',t-T(141),1.0),(1.0,0.5,0.5),(1.05,0.5,0.45))[0])
    def a30(t): return out(ph('close',t,T(146),T(148),scr('p_run',t-T(141),1.0),(1.0,0.5,0.5),(1.04,0.5,0.5))[0])
    def a31(t): f,_=g('dusk',t,T(148),v.AV0,30,(1.0,0.5,0.5),(1.25,0.5,0.42),2.8); b=to_img(f); sign(b,t,w(154)-0.05,540,400,'САМЫЙ ДЛИННЫЙ','ЗАБЕГ?',0.98); return b
    return [(0.0,a0,L),(T(7),a1,L),(T(14),a2,1400),(T(18),a3,L),(T(23),a4,L),(T(27),a5,L),(T(32),a6,LM),(T(43),a7,L),(T(48),a8,1400),(T(55),a9,L),(T(57),a10,LM),(T(61),a11,L),(T(63),a12,L),(T(70),a13,L),(T(76),a14,L),(T(79),a15,L),(T(81),a16,L),(T(84),a17,L),(T(89),a18,L),
            (T(98),a19,L),(T(101),a20,L),(T(103),a21,1420),(T(110),a22,1640),(T(115),a23,700),(T(118),a24,L),(T(126),a25,1480),(T(128),a26,1600),(T(130),a27,L),(T(135),a28,L),(T(141),a29,L),(T(146),a30,1480),(T(148),a31,L)]
setup(B,sc,KEY,0.60,clock=lambda t: 19*60+20)
v.tops=((0.0,c(14),'ГЛУДИН — ГИРАН'),(c(14),c(115),'2006'),(c(115),99,'2026'))
AV0,TOT,NF=v.AV0,v.TOT,v.NF
def cover_img():
    f,M=fm(np.asarray(Image.open(S+'dw_grass/f0095.jpg').convert('RGB')),0,0,1,(1.35,0.5,0.40),(1.35,0.5,0.40),1.5); b=to_img(f); b=R_dim(b); return cover_text(b,(('40 МИНУТ',1330,AMB,230),('ПЕШКОМ',1530,D.CAPC,190),('ДО ГИРАНА',1700,D.CAPC,150)))
def R_dim(b): a=np.asarray(b.convert('RGB')).astype(np.float32); k=1-0.72*np.clip((np.arange(H)-1050)/330,0,1)[:,None,None]; return Image.fromarray((a*k).astype(np.uint8)).convert('RGBA')
if __name__=='__main__': main(cover_img)
