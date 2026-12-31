# Musique de fond originale (générée), libre de droits
import numpy as np, wave
sr=44100; T=67.5; N=int(sr*T); bpm=96; beat=60/bpm; bar=4*beat
t=np.arange(N)/sr
f=lambda m:440*2**((m-69)/12)
pad=np.zeros(N); arp=np.zeros(N); bass=np.zeros(N); drum=np.zeros(N)
prog=[([60,64,67],36),([59,62,67],43),([57,60,64],45),([57,60,65],41)]
rng=np.random.default_rng(3)
def add(buf,start,sig):
    i=int(start*sr); j=min(N,i+len(sig))
    if i<N: buf[i:j]+=sig[:j-i]
def tone(freq,dur,dec,harm=(1,.5,.2)):
    n=int(dur*sr); x=np.arange(n)/sr
    s=sum(a*np.sin(2*np.pi*freq*(k+1)*x) for k,a in enumerate(harm))
    env=np.exp(-x/dec)*np.minimum(1,x/0.005)
    return s*env
nb=int(np.ceil(T/bar))
for b in range(nb):
    ch,root=prog[b%4]; s0=b*bar
    last=b>=nb-2
    if last: ch,root=prog[0]
    # nappe
    n=int(bar*sr*1.15); x=np.arange(n)/sr
    env=np.minimum(1,x/0.5)*np.minimum(1,np.maximum(0,(bar*1.15-x)/0.7))
    for m in ch:
        for d in (0.997,1.003):
            add(pad,s0,0.05*env*(np.sin(2*np.pi*f(m)*d*x)+0.3*np.sin(4*np.pi*f(m)*d*x)+0.12*np.sin(6*np.pi*f(m)*d*x)))
    if b>=2:
        pat=[0,1,2,1,2,1,0,1] if b%2 else [0,2,1,2,0,2,1,2]
        for k in range(8):
            if last and k>0: break
            m=ch[pat[k]]+12 + (12 if b>=20 and k%4==2 else 0)
            add(arp,s0+k*beat/2,0.11*tone(f(m),1.2 if not last else 4,0.35 if not last else 1.5,(1,.4,.15,.05)))
        for k in (0,2):
            if last and k>0: break
            add(bass,s0+k*beat,0.28*tone(f(root),beat*2,0.6 if not last else 2.5,(1,.35,.1)))
        if not last:
            for k in range(4):
                if k in (0,2):
                    n=int(0.25*sr); x=np.arange(n)/sr; ph=2*np.pi*np.cumsum(45+75*np.exp(-x/0.03))/sr
                    add(drum,s0+k*beat,0.55*np.sin(ph)*np.exp(-x/0.09))
                if k in (1,3) and b>=6:
                    n=int(0.2*sr); w=rng.standard_normal(n); w=np.diff(w,prepend=0)
                    add(drum,s0+k*beat,0.07*w*np.exp(-np.arange(n)/sr/0.07))
                if b>=4:
                    n=int(0.05*sr); w=np.diff(rng.standard_normal(n),prepend=0)
                    add(drum,s0+k*beat+beat/2,0.03*w*np.exp(-np.arange(n)/sr/0.015))
wet=pad+arp
rev=wet.copy()
for d,g in ((0.23,.3),(0.41,.22),(0.67,.15),(0.97,.1)):
    k=int(d*sr); rev[k:]+=g*wet[:-k]
mix=rev+bass+drum
fade=np.minimum(1,t/1.5)*np.minimum(1,(T-t)/3)
mix=np.tanh(1.2*mix)*fade
mix=mix/np.max(np.abs(mix))*0.85
st=np.stack([mix,np.roll(mix,int(0.012*sr))*0.97],1)
w=wave.open('music.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((st*32767).astype('<i2').tobytes());w.close()
print('ok',T)
