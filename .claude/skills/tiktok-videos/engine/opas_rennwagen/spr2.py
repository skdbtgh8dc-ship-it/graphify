import torch,os,soundfile as sf
T=os.getcwd();os.chdir('../cb');torch.set_num_threads(3);_l=torch.load;torch.load=lambda *a,**k:_l(*a,**{**k,'map_location':'cpu'})
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
m=C.from_local('m','cpu')
for v,id,t,r,g in ((2,'l9','Moment mal. Hier liegt ja ein Brief für mich.','ref5',.5),(3,'l9','Moment mal, was ist das? Das ist ja ein Brief!','ref5',.5)):
    torch.manual_seed(500+v*7);x=m.generate(t,language_id='de',audio_prompt_path=f'{T}/{r}.wav',exaggeration=g,cfg_weight=.45,temperature=.65);sf.write(f'{T}/auf/{id}_{v}.wav',x.squeeze().cpu().numpy(),m.sr)
