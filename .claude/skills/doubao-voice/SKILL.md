---
name: doubao-voice
description: Generate narration in Steven's own cloned voice ("steven_voice", Doubao 豆包语音 voice clone, speaker ID S_hgDXnnfk2) with scripts/doubao_tts.py. Use whenever a video needs narration in the user's voice, "my voice", "my Doubao voice" or "steven_voice", and for narration in any video that doesn't name another voice. Works with any format or one-off video.
---

# Doubao voice (Steven's cloned voice)

- **Voice:** `steven_voice`, speaker ID **`S_hgDXnnfk2`** (豆包语音 console → 声音复刻). This is the default narration voice for this repo.
- **Script:** `scripts/doubao_tts.py` (next to this file; Python 3 standard library only).

```bash
T=.claude/skills/doubao-voice/scripts/doubao_tts.py
python3 $T "Most people don't know this place exists." work/<slug>/vo.mp3
python3 $T --file work/<slug>/script.txt work/<slug>/vo.mp3 --rate 10
```

Options: `--voice S_...` (another clone), `--rate -50..100` (0 normal; small steps like 10–20 make it livelier), `--lang en` (pins the language when the text is English), `--resource seed-icl-2.0|seed-icl-1.0|volc.megatts.default` (steven_voice works on `seed-icl-2.0`, voice clone 2.0, tested Dec 2026; English text works with `--lang en`).

## Key (never in this repo; the repo is public)

The API key for `openspeech.bytedance.com` is saved in the cloud environment's settings as a network secret (header `X-Api-Key`), and the proxy injects it, so the script needs no variable. Locally, set `DOUBAO_SPEECH_API_KEY` (new console), or `DOUBAO_SPEECH_APP_ID` + `DOUBAO_SPEECH_ACCESS_TOKEN` (old console). The text-model `ARK_API_KEY` does not work for speech. Console: https://console.volcengine.com/speech/app

## Narration workflow (any video)

1. Write the script to the footage: watch it first (contact sheet: `.claude/skills/china-spot-video/scripts/sheet.py <video> 1`), and time lines to the shots.
2. Generate **one continuous take** of the whole script, not line by line (line-by-line takes sound stop-start).
3. Get word times with Whisper (`.claude/skills/real-or-hype-video/scripts/wtx.py vo.mp3`) to place cuts, captions and graphics.
4. Normalise the voice (`loudnorm=I=-16:TP=-1.5:LRA=11`), duck the original audio or music under it, and master the mix to about -15 LUFS.
5. Check the take with Whisper for dropped or mispronounced words before cutting to it; regenerate if wrong.
