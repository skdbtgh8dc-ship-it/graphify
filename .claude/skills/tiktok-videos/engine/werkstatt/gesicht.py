# erfundene Gesichter (keine echten Personen)
import torch,sys
from diffusers import AutoPipelineForText2Image as P
torch.set_num_threads(2);p=P.from_pretrained('../sd',torch_dtype=torch.float32,variant='fp16',safety_checker=None);p.set_progress_bar_config(disable=True)
B='passport photo, perfectly frontal symmetrical face, looking at camera, mouth closed, flat even lighting, plain light grey background, sharp skin detail, '
Q=dict(M=B+'extreme close up of head, grumpy heavy 58 year old german car mechanic, short grey hair, thick grey full beard, tired eyes, bushy eyebrows',
K=B+'skeptical thin pale 42 year old office clerk, neat side parted blond hair, clean shaven smooth chin, round thin glasses, raised eyebrows',
A=B+'friendly 19 year old young man apprentice, messy ginger red hair, freckles, clean shaven, bored expression')
for s in range(int(sys.argv[1]),int(sys.argv[2])):
    for k,q in Q.items():p(q,num_inference_steps=4,guidance_scale=0.0,height=512,width=512,generator=torch.Generator().manual_seed(60+s)).images[0].save(f'ges/{k}{s}.png');print(k,s,flush=True)
