# Doubao (Volcengine) TTS V3 with the creator's cloned voice.  usage: dbtts.py <speaker_id> "<text>" out.mp3 [resource_id] [speech_rate]
# The X-Api-Key is injected by the environment's network secret for openspeech.bytedance.com.
import sys,json,base64,uuid,urllib.request
spk,text,out=sys.argv[1:4]; res=sys.argv[4] if len(sys.argv)>4 else 'seed-icl-2.0'; rate=int(sys.argv[5]) if len(sys.argv)>5 else 0
body=json.dumps({"user":{"uid":"realorhype"},"req_params":{"text":text,"speaker":spk,
      "audio_params":{"format":"mp3","sample_rate":48000,"speech_rate":rate},
      "additions":json.dumps({"explicit_language":"en","disable_markdown_filter":True})}}).encode()
req=urllib.request.Request('https://openspeech.bytedance.com/api/v3/tts/unidirectional',data=body,method='POST',headers={
    'X-Api-Key':'placeholder','X-Api-Resource-Id':res,'X-Api-Request-Id':str(uuid.uuid4()),'Content-Type':'application/json'})
raw=urllib.request.urlopen(req,timeout=120).read().decode('utf8','replace')
dec=json.JSONDecoder(); i=0; audio=b''; last=None
while i<len(raw):
    while i<len(raw) and raw[i] in ' \r\n': i+=1
    if i>=len(raw): break
    o,i=dec.raw_decode(raw,i); last=o
    if o.get('data'): audio+=base64.b64decode(o['data'])
code=(last or {}).get('code', (last or {}).get('header',{}).get('code'))
if not audio or code not in (0,20000000): print('ERR',json.dumps(last)[:300]); sys.exit(1)
open(out,'wb').write(audio); print('ok',len(audio))
