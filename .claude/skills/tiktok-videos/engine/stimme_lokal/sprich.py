# sprich.py <n> <threads> : Sätze mit der eigenen Stimme „Asozial (Proll)“ (Hörprobe als Vorlage) sprechen
import sys,torch,json,os,time,soundfile as sf
torch.set_num_threads(int(sys.argv[2]))
_l=torch.load;torch.load=lambda *a,**k:_l(*a,**{**k,'map_location':'cpu'})
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
import inspect
if '-i' in sys.argv: print(inspect.getsource(C.from_local));print(inspect.signature(C.generate));sys.exit()
m=C.from_local('m','cpu')
S=json.load(open('saetze_e.json'));w=[int(x) for x in sys.argv[1].split(',')]
os.makedirs('auf',exist_ok=True)
for v in range(int(sys.argv[3])):
    for i in w:
        id,txt,ex,cfg,te=S[i];t=time.time();torch.manual_seed(100*v+i+int(sys.argv[4]) if len(sys.argv)>4 else 100*v+i)
        x=m.generate(txt,language_id='de',audio_prompt_path='vorlage.wav',exaggeration=ex,cfg_weight=cfg,temperature=te)
        sf.write(f'auf/{id}_{v}.wav',x.squeeze().cpu().numpy(),m.sr);print(id,v,round(x.shape[-1]/m.sr,2),'s in',round(time.time()-t),flush=True)
