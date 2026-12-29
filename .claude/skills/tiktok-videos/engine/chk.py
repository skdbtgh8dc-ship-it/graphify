import sherpa_onnx,soundfile as sf,sys,numpy as np,json
d='models/sherpa-onnx-whisper-small/small-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language='de',num_threads=2)
for ep in sys.argv[1:]:
    a,sr=sf.read(f'out/{ep}_vo.wav',dtype='float32'); a=a[:,0]
    for l in json.load(open(f'out/{ep}.json'))['lines']:
        if l['who']=='-':continue
        s=r.create_stream(); s.accept_waveform(sr,a[int(l['s']*sr):int(l['e']*sr)]); r.decode_stream(s); print(l['id'],s.result.text)
