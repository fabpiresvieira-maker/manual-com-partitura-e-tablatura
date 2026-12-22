import logging; logging.disable(50)
from basic_pitch.inference import predict
from pathlib import Path; import basic_pitch
_,_,ev=predict('t.wav',Path(basic_pitch.__file__).parent/'saved_models/icassp_2022/nmp.onnx'); print(len(ev))
