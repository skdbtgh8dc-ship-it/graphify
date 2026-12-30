import json,numpy as np,soundfile as sf,sherpa_onnx,sys
d='models/sherpa-onnx-whisper-small/small-';r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language='de',num_threads=4)
def f(x,sr): 
    n=int(len(x)*16000/sr);X=np.fft.rfft(x);x=np.fft.irfft(X[:n//2+1],n).astype('f')*n/len(x);P=[]
    for i in range(0,len(x)-1024,320):
        w=x[i:i+1024]*np.hanning(1024)
        if np.sqrt(np.mean(w*w))<.02: continue
        c=np.fft.irfft(np.abs(np.fft.rfft(w,4096))**2)[:300];k=40+int(np.argmax(c[40:267]))
        if c[k]>.45*c[0]: P.append(16000/k)
    return x,float(np.median(P)) if P else 0
A={l['id']:l for l in json.load(open('r2_alt.json'))['lines']};N=json.load(open('out/reihe2.json'));print('Bilder',N['frames'])
a,sa=sf.read('r2_alt_vo.wav',dtype='float32');n,sn=sf.read('out/reihe2_vo.wav',dtype='float32')
if a.ndim>1:a=a.mean(1)
if n.ndim>1:n=n.mean(1)
for l in N['lines']:
    if l['who'] not in 'EMULVFW':continue
    o=A[l['id']];_,p=f(a[int(o['s']*sa):int(o['e']*sa)],sa);x,q=f(n[int(l['s']*sn):int(l['e']*sn)],sn)
    s=r.create_stream();s.accept_waveform(16000,np.concatenate([np.zeros(4000,'f'),x,np.zeros(8000,'f')]));r.decode_stream(s);print(l['id'],l['who'],f"{p:.0f}->{q:.0f} Hz  {l['e']-l['s']-o['e']+o['s']:+.2f}s",s.result.text,flush=True)
