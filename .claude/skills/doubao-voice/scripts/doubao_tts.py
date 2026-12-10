#!/usr/bin/env python3
# Text to speech with a Doubao (豆包语音 / Volcengine) cloned voice, HTTP V3 one-shot API.
# usage: doubao_tts.py "<text>" <out.mp3|wav> [--voice S_hgDXnnfk2] [--rate 0] [--lang en] [--resource seed-icl-2.0]
#        doubao_tts.py --file script.txt <out.mp3> ...
# Auth, first that is set: DOUBAO_SPEECH_API_KEY (new console, X-Api-Key) | DOUBAO_SPEECH_APP_ID + DOUBAO_SPEECH_ACCESS_TOKEN
# (old console). With neither, a placeholder X-Api-Key is sent: the cloud proxy injects the real key saved for
# openspeech.bytedance.com. --rate is speech_rate, -50 (slow) .. 100 (fast), 0 = normal.
# Without --resource it tries voice-clone 2.0, then 1.0, and prints which one worked.
import argparse, base64, json, os, sys, urllib.request, urllib.error, uuid

URL = "https://openspeech.bytedance.com/api/v3/tts/unidirectional"
DEFAULT_VOICE = "S_hgDXnnfk2"  # steven_voice
RESOURCES = ["seed-icl-2.0", "seed-icl-1.0", "volc.megatts.default"]

ap = argparse.ArgumentParser()
ap.add_argument("text", nargs="?"); ap.add_argument("out")
ap.add_argument("--file"); ap.add_argument("--voice", default=os.environ.get("DOUBAO_VOICE", DEFAULT_VOICE))
ap.add_argument("--rate", type=int, default=0); ap.add_argument("--lang")
ap.add_argument("--resource"); ap.add_argument("--sample-rate", type=int, default=24000)
a = ap.parse_args()
if a.file: a.out, a.text = a.text or a.out, open(a.file, encoding="utf-8").read().strip()
if not a.text: sys.exit("no text")
fmt = "wav" if a.out.lower().endswith(".wav") else "mp3"

def headers(resource):
    h = {"Content-Type": "application/json", "X-Api-Resource-Id": resource, "X-Api-Request-Id": str(uuid.uuid4())}
    if os.environ.get("DOUBAO_SPEECH_API_KEY"): h["X-Api-Key"] = os.environ["DOUBAO_SPEECH_API_KEY"]
    elif os.environ.get("DOUBAO_SPEECH_APP_ID") and os.environ.get("DOUBAO_SPEECH_ACCESS_TOKEN"):
        h["X-Api-App-Id"] = os.environ["DOUBAO_SPEECH_APP_ID"]; h["X-Api-Access-Key"] = os.environ["DOUBAO_SPEECH_ACCESS_TOKEN"]
    else: h["X-Api-Key"] = "proxy-injected"
    return h

def synth(resource):
    params = {"text": a.text, "speaker": a.voice,
              "audio_params": {"format": fmt, "sample_rate": a.sample_rate, "speech_rate": a.rate}}
    if a.lang: params["additions"] = json.dumps({"explicit_language": a.lang})
    body = json.dumps({"user": {"uid": "video-toolbox"}, "req_params": params}).encode()
    req = urllib.request.Request(URL, data=body, headers=headers(resource))
    try: raw = urllib.request.urlopen(req, timeout=180).read().decode()
    except urllib.error.HTTPError as e: return None, f"HTTP {e.code}: {e.read()[:300].decode(errors='replace')}"
    audio, dec, i, last = bytearray(), json.JSONDecoder(), 0, None
    while i < len(raw):  # the body is a stream of JSON objects, one per chunk
        while i < len(raw) and raw[i].isspace(): i += 1
        if i >= len(raw): break
        obj, i = dec.raw_decode(raw, i); last = obj
        if obj.get("data"): audio += base64.b64decode(obj["data"])
        elif obj.get("code") not in (0, 20000000, None): return None, f"code {obj.get('code')}: {obj.get('message')}"
    return (bytes(audio), None) if audio else (None, f"no audio; last message {last}")

errs = []
for r in ([a.resource] if a.resource else RESOURCES):
    audio, err = synth(r)
    if audio:
        open(a.out, "wb").write(audio); print(f"OK {a.out} ({len(audio)} bytes, voice {a.voice}, resource {r})"); break
    errs.append(f"{r}: {err}")
else: sys.exit("Doubao TTS failed:\n  " + "\n  ".join(errs))
