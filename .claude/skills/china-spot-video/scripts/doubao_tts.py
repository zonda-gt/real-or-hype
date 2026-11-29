# Doubao voice clone TTS (豆包语音 声音复刻 2.0). The key is proxy-injected for
# openspeech.bytedance.com (header X-Api-Key). Voice ids look like S_xxxxxxxx;
# the creator's own clone is S_hgDXnnfk2. Only resource seed-icl-2.0 is enabled.
# speech_rate: -50..100 (0 = normal; vo_take.py speeds up the rest with atempo).
import base64,json,urllib.request,time
URL="https://openspeech.bytedance.com/api/v3/tts/unidirectional"
def tts(speaker,text,out,speech_rate=10,resource="seed-icl-2.0"):
    body={"user":{"uid":"chinapal"},"req_params":{"text":text,"speaker":speaker,
          "audio_params":{"format":"mp3","sample_rate":44100,"speech_rate":speech_rate}}}
    for t in range(3):
        try:
            req=urllib.request.Request(URL,data=json.dumps(body).encode(),headers={"X-Api-Key":"proxy-injected","X-Api-Resource-Id":resource,"Content-Type":"application/json"})
            audio=b""; err=None
            for line in urllib.request.urlopen(req,timeout=180).read().decode().splitlines():
                line=line.strip()
                if not line: continue
                d=json.loads(line); code=(d.get("header") or d).get("code",d.get("code"))
                if d.get("data"): audio+=base64.b64decode(d["data"])
                elif code not in (None,0,20000000): err=d
            if audio and not err: open(out,"wb").write(audio); return True
            print("ERR",err)
        except Exception as e: print("ERR",e)
        time.sleep(2)
    return False
