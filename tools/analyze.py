import json, librosa, numpy as np
from faster_whisper import WhisperModel
y,sr=librosa.load('organism.mp3',sr=22050)
tempo,beats=librosa.beat.beat_track(y=y,sr=sr,units='time')
rms=librosa.feature.rms(y=y)[0]; t=librosa.times_like(rms,sr=sr)
sec=[float(np.mean(rms[(t>=s)&(t<s+2)])) for s in np.arange(0,120,2)]
m=WhisperModel('small',device='cpu',compute_type='int8')
segs,info=m.transcribe(librosa.load('w.wav',sr=16000)[0],word_timestamps=True,language='en',vad_filter=False)
words=[]
for s in segs:
    for w in s.words: words.append([w.word.strip(),round(w.start,2),round(w.end,2)])
json.dump({'tempo':float(np.atleast_1d(tempo)[0]),'beats':[round(float(b),3) for b in beats],'energy':sec,'words':words},open('timing.json','w'))
print(tempo,len(beats)); print(' '.join(f"{w[0]}@{w[1]}" for w in words)); print([round(e,3) for e in sec])
