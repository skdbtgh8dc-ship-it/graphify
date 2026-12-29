import sherpa_onnx,numpy as np
D='models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
def lade():
    return sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(supertonic=sherpa_onnx.OfflineTtsSupertonicModelConfig(duration_predictor=D+'duration_predictor.int8.onnx',text_encoder=D+'text_encoder.int8.onnx',vector_estimator=D+'vector_estimator.int8.onnx',vocoder=D+'vocoder.int8.onnx',tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=D+'voice.bin'),num_threads=2)))
def sprich(t,txt,sid,speed=1.0,steps=12):
    g=sherpa_onnx.GenerationConfig();g.sid=sid;g.speed=speed;g.num_steps=steps;g.extra['lang']='de'
    a=t.generate(txt,g);return np.array(a.samples),a.sample_rate
