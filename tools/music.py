# Original synthesized backing track (made here, no third-party audio).
import numpy as np, wave, sys
sr=44100
def note(f,t): return 440*2**((f-69)/12)
def pad(freqs,dur,amp=0.12):
    t=np.arange(int(sr*dur))/sr; s=np.zeros_like(t)
    for m in freqs:
        f=note(m,0)
        for det in (-0.12,0,0.12):
            s+=np.sin(2*np.pi*f*(1+det/100)*t)+0.3*np.sin(2*np.pi*2*f*t)
    env=np.minimum(1,t/0.25)*np.minimum(1,(dur-t)/0.3)
    return amp*s/len(freqs)/3*env
def kick(dur=0.35):
    t=np.arange(int(sr*dur))/sr; f=50+90*np.exp(-t*30); return 0.9*np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*9)
def hat(dur=0.06):
    n=int(sr*dur); return 0.08*np.random.randn(n)*np.exp(-np.arange(n)/sr*60)
def track(seconds, bpm=96, style='build', seed=1):
    np.random.seed(seed); beat=60/bpm; N=int(sr*seconds); out=np.zeros(N+sr)
    prog=[[57,60,64,69],[53,57,60,65],[48,55,60,64],[55,59,62,67]]  # Am F C G
    bar=4*beat; i=0; t=0.0
    while t<seconds:
        ch=prog[i%4]; p=pad(ch,bar); s=int(t*sr); out[s:s+len(p)]+=p[:len(out)-s]
        bass=pad([ch[0]-12],bar,0.18); out[s:s+len(bass)]+=bass[:len(out)-s]
        i+=1; t+=bar
    k=kick(); h=hat()
    nb=int(seconds/beat)
    for b in range(nb):
        s=int(b*beat*sr); prog_frac=b/nb
        if style!='calm' and (style=='drive' or prog_frac>0.25):
            out[s:s+len(k)]+=k[:len(out)-s]
        if style!='calm':
            for half in (0.5,):
                hs=int((b+half)*beat*sr); out[hs:hs+len(h)]+=h[:len(out)-hs]*(0.6+0.8*prog_frac)
        # arpeggio in the second half
        if prog_frac>0.5 or style=='drive':
            ch=prog[(b//4)%4]
            for j in range(2):
                f=note(ch[(b*2+j)%4]+12,0); n=int(beat/2*sr); tt=np.arange(n)/sr
                a=0.05*np.sin(2*np.pi*f*tt)*np.exp(-tt*6); s2=int((b+j/2)*beat*sr); out[s2:s2+n]+=a[:len(out)-s2]
    out=out[:N]; fade=int(sr*1.0); out[:int(sr*0.3)]*=np.linspace(0,1,int(sr*0.3)); out[-fade:]*=np.linspace(1,0,fade)
    out=np.tanh(out*1.4)*0.6
    st=np.stack([out,out],1); data=(st*32767).astype('<i2').tobytes()
    return data
if __name__=='__main__':
    sec=float(sys.argv[1]); style=sys.argv[3] if len(sys.argv)>3 else 'build'
    w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(track(sec,style=style)); w.close()
