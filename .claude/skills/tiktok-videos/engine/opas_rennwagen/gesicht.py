# erfundene Trickfilm-Gesichter
import torch,sys
from diffusers import AutoPipelineForText2Image as P
torch.set_num_threads(2);p=P.from_pretrained('../sd',torch_dtype=torch.float32,variant='fp16',safety_checker=None);p.set_progress_bar_config(disable=True)
B='stylized 3d animated game character, head portrait, perfectly frontal symmetrical face, looking at camera, mouth closed, flat even lighting, plain light grey background, smooth painted skin, strong eyebrows, '
Q=dict(L=B+'handsome 20 year old young man, short dark brown hair, clean shaven, determined',O=B+'kind 75 year old grandmother, silver grey hair, warm smile, wrinkles, no glasses',S=B+'grumpy 60 year old heavy man, bald, big grey moustache, red nose',N=B+'arrogant 25 year old man, blond slicked hair, clean shaven, smirk',M=B+'mocking 25 year old man, black curly hair, short beard')
for s in range(int(sys.argv[1]),int(sys.argv[2])):
    for k,q in Q.items():p(q,num_inference_steps=4,guidance_scale=0.0,height=512,width=512,generator=torch.Generator().manual_seed(100+s)).images[0].save(f'ges/{k}{s}.png');print(k,s,flush=True)
