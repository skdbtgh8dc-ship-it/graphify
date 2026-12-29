import sherpa_onnx,soundfile as sf,json,sys
d='models/sherpa-onnx-whisper-small/small-';r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language='de',num_threads=4)
a,sr=sf.read(f'out/{sys.argv[1]}.wav',dtype='float32');a=a[:,0]
for l in json.load(open(f'out/{sys.argv[1]}.json'))['lines']:
    if l['who']=='-':continue
    s=r.create_stream();s.accept_waveform(sr,a[max(0,int((l['s']-.15)*sr)):int((l['e']+.2)*sr)]);r.decode_stream(s);print(l['id'],l['who'],' '.join(w['w'] for w in l['words']),'=>',s.result.text)
