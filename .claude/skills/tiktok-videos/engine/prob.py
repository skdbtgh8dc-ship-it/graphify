# ve/bin/python prob.py <folge> <rolle> "Satz" "Satz" …  – Aussprache testen, ohne die ganze Folge zu bauen
import sys,re; EP_,RO,LI=sys.argv[1],sys.argv[2],sys.argv[3:]; sys.argv=['x']
src=open('audio3.py').read(); src=src[:src.rindex('\nfor e in _a')] if '\nfor e in _a' in src else src
exec(src); FOLGE=EP_
import sherpa_onnx; d='models/sherpa-onnx-whisper-small/small-';R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language='de',num_threads=2)
for t in LI:
    x=np.asarray(say(RO,t),dtype='float32'); s=R.create_stream(); s.accept_waveform(SR,np.concatenate([np.zeros(4000,'float32'),x,np.zeros(6000,'float32')])); R.decode_stream(s); print(t,'=>',s.result.text,flush=True)
