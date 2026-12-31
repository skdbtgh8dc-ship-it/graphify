import sys,torch,os,time,soundfile as sf
from zeilen import *
os.chdir('../cb');torch.set_num_threads(2);_l=torch.load;torch.load=lambda *a,**k:_l(*a,**{**k,'map_location':'cpu'})
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
m=C.from_local('m','cpu');os.makedirs('../ns/auf',exist_ok=True);L=[z for z in Z if z[1] in JU][int(sys.argv[1])::2]
for v in range(1):
    for id,w,u,t,_ in L:
        if os.path.exists(f'../ns/auf/{id}_{v}.wav'):continue
        t0=time.time();torch.manual_seed(1300+v*31+len(u));x=m.generate(t or u,language_id='de',audio_prompt_path='vorlage.wav',exaggeration=[1.05,.9,.8][v],cfg_weight=[.3,.4,.5][v],temperature=.75);sf.write(f'../ns/auf/{id}_{v}.wav',x.squeeze().cpu().numpy(),m.sr);print(id,v,round(x.shape[-1]/m.sr,2),round(time.time()-t0),flush=True)
