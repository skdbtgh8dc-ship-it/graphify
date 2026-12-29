import sherpa_onnx as s,soundfile as sf,numpy as np,glob
v=glob.glob('models/sp/*/vocals*')[0];a=glob.glob('models/sp/*/accomp*')[0]
c=s.OfflineSourceSeparationConfig(model=s.OfflineSourceSeparationModelConfig(spleeter=s.OfflineSourceSeparationSpleeterModelConfig(vocals=v,accompaniment=a),num_threads=4))
x,sr=sf.read('tt14/r44.wav',dtype='float32',always_2d=True);o=s.OfflineSourceSeparation(c).process(sample_rate=sr,samples=np.ascontiguousarray(x.T))
for n,q in zip(('stimme','musik'),o.stems): sf.write(f'tt14/{n}.wav',np.array(q.data).T,o.sample_rate)
