import torch,os,sys,time,soundfile as sf
from zeilen import *
T=os.getcwd();os.chdir('../cb');torch.set_num_threads(3);_l=torch.load;torch.load=lambda *a,**k:_l(*a,**{**k,'map_location':'cpu'})
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
m=C.from_local('m','cpu');R=sys.argv[1]
for v in range(int(sys.argv[2]),int(sys.argv[3])):
    for id,w,u,t,_,g in Z:
        f=f'{T}/auf/{id}_{v}.wav'
        if w not in R or os.path.exists(f):continue
        torch.manual_seed(170+v*13+len(u));x=m.generate(t or u,language_id='de',audio_prompt_path=T+'/'+ST[w][0],exaggeration=g,cfg_weight=.5 if g<.5 else .35,temperature=.7);sf.write(f,x.squeeze().cpu().numpy(),m.sr)
