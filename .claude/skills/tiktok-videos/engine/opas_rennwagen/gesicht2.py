# erfundene Trickfilm-Gesichter
import torch,sys
from diffusers import AutoPipelineForText2Image as P
torch.set_num_threads(2);p=P.from_pretrained('../sd',torch_dtype=torch.float32,variant='fp16',safety_checker=None);p.set_progress_bar_config(disable=True)
B='stylized 3d animated game character, head portrait, perfectly frontal symmetrical face, looking at camera, mouth closed, flat even lighting, plain light grey background, smooth painted skin, strong eyebrows, '
B2='animated family movie character, 3d render, full head visible with hair, perfectly frontal symmetrical face, looking at camera, mouth closed, soft even lighting, plain light grey background, clean smooth skin, '
Q=dict(L=B2+'friendly likeable 20 year old young man, tousled dark brown hair, big kind hopeful brown eyes, soft face',N=B2+'cocky 25 year old man, blond hair combed back, blue eyes, slight smirk, clean shaven')
for s in range(int(sys.argv[1]),int(sys.argv[2])):
    for k,q in Q.items():p(q,num_inference_steps=4,guidance_scale=0.0,height=512,width=512,generator=torch.Generator().manual_seed(100+s)).images[0].save(f'ges/{k}n{s}.png');print(k,s,flush=True)
