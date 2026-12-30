import json,numpy as np,subprocess,wave
R=44100;D=68.6;N=int(R*D);rng=np.random.default_rng(1)
fx=np.zeros(N);mu=np.zeros(N)
def add(b,t,s,g):
    i=int(t*R)
    if i<0 or i>=N:return
    s=s[:N-i];b[i:i+len(s)]+=s*g
def tt(d):return np.arange(int(d*R))/R
def pop(f):t=tt(.12);return np.sin(2*np.pi*(f*t+f*.02*(1-np.exp(-t*40))))*np.exp(-t*45)
def whoosh():
    t=tt(.6);n=rng.standard_normal(len(t));o=np.zeros_like(n);y=0
    a=.03+.25*np.sin(np.pi*t/.6)**2
    for i in range(len(n)):y+=a[i]*(n[i]-y);o[i]=y
    return o*np.sin(np.pi*t/.6)**1.5
def pluck(f,d=.9):t=tt(d);return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*6)+.12*np.sin(6*np.pi*f*t)*np.exp(-t*12))*np.exp(-t*5)*np.minimum(1,t*300)
last=-1
for k,t in sorted(json.load(open('ev.json')),key=lambda x:x[1]):
    if k=='wipe':add(fx,t,whoosh(),.5)
    elif t-last>.1:add(fx,t,pop({'pop':520,'drop':700,'up':380,'up2':380,'L':300,'R':300}.get(k,500)),.16);last=t
def bell(f,d=2.2):t=tt(d);return (np.sin(2*np.pi*f*t)*np.exp(-t*2.6)+.4*np.sin(2*np.pi*f*3.0*t)*np.exp(-t*7)+.18*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*16))*np.minimum(1,t*500)
n=lambda k:440*2**((k-69)/12)
B=60/112;H=[(60,64,67),(57,60,64),(65,69,72),(67,71,74),(64,67,71),(57,60,64),(62,65,69),(67,71,74)]
ML=[76,79,84, 83,79,None, 81,84,88, 86,None,83, 84,83,79, 76,None,79, 77,81,86, 83,None,None]
b=0
while b*B<D:
    h=H[(b//3)%8];t=b*B
    add(mu,t,bell(n(h[0]-12 if b%3==0 else h[b%3])),.34 if b%3==0 else .15)
    x=ML[b%24]
    if x:add(mu,t,bell(n(x)),.2);add(mu,t+.23,bell(n(x)),.045)
    if b%3==0:
        for y in h:
            q=tt(3*B+.3);add(mu,t,np.sin(2*np.pi*n(y-12)*q)*np.sin(np.pi*q/q[-1])**1.2,.07)
    b+=1
e=np.minimum(1,np.minimum(np.arange(N)/R/.4,(N-np.arange(N))/R/1.6));mu*=e*.8
for n,x in(('fx',fx),('mu',mu)):
    w=wave.open(n+'.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((np.clip(x,-1,1)*32000).astype('<i2').tobytes());w.close()
