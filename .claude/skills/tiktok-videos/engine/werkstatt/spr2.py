import torch,os,sys,soundfile as sf
T=os.getcwd();os.chdir('../cb');torch.set_num_threads(4);_l=torch.load;torch.load=lambda *a,**k:_l(*a,**{**k,'map_location':'cpu'})
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
m=C.from_local('m','cpu')
for v,id,t,r,g in ((5,'a5','Die sagt, das Doppelte.','ref5',.5),(6,'a5','Sie sagt: Das Doppelte!','ref5',.6),(2,'m8','Fürs Wissen, wo mer gucken muss.','refm',.35),(2,'k1','Die Ka-Ie sagt, mein Turbolader ist kaputt!','ref7',.6),(2,'a5','Das Doppelte!','ref5',.5),(2,'a2','Chef! Ich hab den Turbolader gefunde!','ref5',.6),(3,'m8','Fürs Wisse... wo mer gucke muss.','refm',.35),(3,'k1','Die Kah Ih sagt: Mein Turbolader ist kaputt!','ref7',.5),(3,'a5','Des Doppelte.','ref5',.4),(4,'m8','Fürs Wissen, wo man gucken muss.','refm',.35),(3,'a2','Chef. I hab den Turbolader gefunde.','ref5',.45)):
    if id!='a5' or v<5:continue
    if os.path.exists(f'{T}/auf/{id}_{v}.wav'):continue
    torch.manual_seed(500+v*7);x=m.generate(t,language_id='de',audio_prompt_path=f'{T}/{r}.wav',exaggeration=g,cfg_weight=.45,temperature=.65);sf.write(f'{T}/auf/{id}_{v}.wav',x.squeeze().cpu().numpy(),m.sr)
