import numpy as np,wave,os
R=48000;os.makedirs('snd',exist_ok=True);rng=np.random.default_rng(2)
def tt(d):return np.arange(int(d*R))/R
def pop(f=520):t=tt(.13);return .3*np.sin(2*np.pi*(f*t+f*.02*(1-np.exp(-t*40))))*np.exp(-t*40)
def who(d=.6,g=.5):
    t=tt(d);n=rng.standard_normal(len(t));a=.03+.22*np.sin(np.pi*t/d)**2;o=np.zeros(len(t));y=0
    for i in range(len(t)):y+=a[i]*(n[i]-y);o[i]=y
    return g*o*np.sin(np.pi*t/d)**1.5
def bell(m,g=.22,d=2):f=440*2**((m-69)/12);t=tt(d);return g*(np.sin(2*np.pi*f*t)*np.exp(-t*2.8)+.35*np.sin(6*np.pi*f*t)*np.exp(-t*8))*np.minimum(1,t*500)
def pad(ms,d,g=.05):t=tt(d);return g*sum(np.sin(2*np.pi*440*2**((m-69)/12)*t) for m in ms)*np.sin(np.pi*t/d)
def mk(n,d,ev):
    b=np.zeros(int(d*R))
    for t,s in ev:i=int(t*R);s=s[:len(b)-i];b[i:i+len(s)]+=s
    b=np.tanh(b*1.3);f=int(.25*R);b[-f:]*=np.linspace(1,0,f);w=wave.open(f'snd/{n}.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((b*30000).astype('<i2').tobytes())
let=[(1.35+i*.14,pop(420+i*55)) for i in [0,1,3,4,5,6]]
sig=[(2.4,bell(67)),(2.62,bell(72)),(2.84,bell(76)),(3.14,bell(79,.28,2.8))]  # sonic logo G-C-E-G
mk('intro',6,[(0,who(.9,.35)),(.45,pop(300)),(.6,who(.4,.3)),(1.75,who(.5,.5)),(0,pad([48,55,60,64],6))]+let+sig+[(3.5,pop(600)),(3.5,who(.3,.25))])
mk('topic',4,[(0,who(.7,.35)),(.5,pop(380)),(.6,pop(450)),(.9,pop(520)),(1.25,pop(640)),(1.3,bell(76)),(1.5,pop(420)),(1.55,bell(79)),(0,pad([48,55,64],4))])
mk('trans',1.4,[(0,who(1.3,.7)),(.38,pop(560)),(.45,bell(79,.15,.9))])
mk('sub',4,[(0,pop(420)),(0,who(.3,.25)),(1.6,pop(700)),(1.72,bell(76)),(1.86,bell(84))])
mk('lt',5,[(0,who(.5,.4)),(.35,pop(460)),(4.5,who(.45,.3))])
for n,d in(('end10',10),('end6',6)):mk(n,d,[(0,who(.7,.3)),(.5,pop(420)),(1,pop(520))]+[(k*.55+.2,bell([67,72,76,79,76,72,69,72,77,81,77,72,67,71,74,79][k%16],.1,1.6)) for k in range(int((d-1.2)/.55))]+[(0,pad([48,55,60,64],d,.035))])
