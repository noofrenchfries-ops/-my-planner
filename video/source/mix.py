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
    elif t-last>.1:add(fx,t,pop({'pop':620,'hl':430,'up':500,'card':240}.get(k,500)),.16);last=t
B=60/104;ch=[(261.63,329.63,392),(220,261.63,329.63),(174.61,220,261.63),(196,246.94,293.66)]
b=0
while b*B<D:
    c=ch[(b//4)%4];t=b*B
    add(mu,t,pluck(c[0]/2,1.1),.5 if b%2==0 else .2)
    for h,(o,n) in enumerate([(0,2),(.5,1)] if b%2 else [(0,0),(.5,2)]):add(mu,t+o*B,pluck(c[n]*2,.6),.22)
    k=tt(.05);add(mu,t+B/2,rng.standard_normal(len(k))*np.exp(-k*110),.07)
    if b%2==0:k=tt(.2);add(mu,t,np.sin(2*np.pi*(50*k+4*(1-np.exp(-k*30))))*np.exp(-k*18),.6)
    b+=1
e=np.minimum(1,np.minimum(np.arange(N)/R/.4,(N-np.arange(N))/R/1.6));mu*=e*.8
for n,x in(('fx',fx),('mu',mu)):
    w=wave.open(n+'.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((np.clip(x,-1,1)*32000).astype('<i2').tobytes());w.close()
