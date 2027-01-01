"""Efeitos sonoros sintetizados (originais, sem amostras de terceiros). mistura([[t,nome],...], duração, wav)"""
import numpy as np,wave
SR=44100;R=np.random.default_rng(4)
def env(n,a,d):t=np.arange(n)/SR;return np.minimum(1,t/a)*np.exp(-t/d)
def bp(x,lo,hi):F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);m=np.exp(-(np.maximum(0,lo-f)/(lo*.3+1))**2)*np.exp(-(np.maximum(0,f-hi)/(hi*.3))**2);return np.fft.irfft(F*m,len(x))
def sn(fs,d,a=.001,am=None):n=int(SR*d*5);t=np.arange(n)/SR;return sum((am[i] if am else 1/(i+1))*np.sin(2*np.pi*f*t) for i,f in enumerate(fs))*env(n,a,d)
def nz(lo,hi,d,a=.002):n=int(SR*d*5);return bp(R.standard_normal(n),lo,hi)*env(n,a,d)
def cat(*x):n=max(map(len,x));o=np.zeros(n);[o.__iadd__(np.pad(i,(0,n-len(i)))) for i in x];return o
def faz(k):
    if k=='apagar':return cat(nz(1800,6000,.008)*1.3,sn([150,90],.05)*.7)*.55
    if k=='acender':return cat(nz(2500,8000,.006),sn([520,780],.22,.02)*.18)*.6
    if k=='moeda':f=R.uniform(2700,3500);return sn([f,f*1.52,f*2.31,f*3.1],.09,am=[.5,.4,.25,.12])*.24
    if k=='papel':return nz(900,7000,.11,.05)*.5
    if k=='pousar':return cat(nz(200,1500,.03)*.8,sn([95,60],.06)*.8)*.6
    if k=='marcador':return nz(1500,5200,.16,.06)*.32
    if k=='carimbo':return cat(nz(80,700,.045)*1.1,sn([72,48],.11)*1.1)*.85
    if k=='vento':return nz(200,1400,.5,.5)*.4
    if k=='encaixe':return cat(nz(600,3000,.012),sn([196,392,588],.3,.004)*.22)*.7
    raise KeyError(k)
def mistura(ev,dur,path):
    o=np.zeros(int(SR*(dur+4)))
    for t,k in ev:x=faz(k);i=int(t*SR);o[i:i+len(x)]+=x[:len(o)-i]
    o=o[:int(SR*dur)];d=int(.021*SR);r=o.copy();r[d:]+=o[:-d]*.18;l=o.copy();d=int(.034*SR);l[d:]+=o[:-d]*.18
    w=wave.open(str(path),'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(np.stack([l,r],1)*.8,-1,1)*32767).astype('<i2').tobytes());w.close()
