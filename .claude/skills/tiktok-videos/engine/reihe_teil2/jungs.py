import sys,torch,os,time,soundfile as sf
from zeilen import *
os.chdir('../cb');torch.set_num_threads(2);_l=torch.load;torch.load=lambda *a,**k:_l(*a,**{**k,'map_location':'cpu'})
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
m=C.from_local('m','cpu');os.makedirs('../t2/auf',exist_ok=True);L=[z for z in Z if z[1] in JU and z[0]!='l1'][int(sys.argv[1])::2]
for v in range(3):
    for id,w,u,t,_ in L:
        t0=time.time();torch.manual_seed(500+v*31+len(u));x=m.generate(t or u,language_id='de',audio_prompt_path='vorlage.wav',exaggeration=[1.05,.9,.8][v],cfg_weight=[.3,.4,.5][v],temperature=.75);sf.write(f'../t2/auf/{id}_{v}.wav',x.squeeze().cpu().numpy(),m.sr);print(id,v,round(x.shape[-1]/m.sr,2),round(time.time()-t0),flush=True)
