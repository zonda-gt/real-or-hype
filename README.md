# Video formats and tools

Everything for making short videos (Instagram Reels / TikTok): each video **format** and each **tool** is a separate Claude Code skill in `.claude/skills/`. None of them is the default. Call the one you want by name; a request that names none is just done as asked, with the tools below.

## Formats (call one by name)

| Call it | What it makes |
|---|---|
| `/real-or-hype-video` or "make a Real or Hype video" | **Real or Hype?** reaction episodes: react to a viral clip of a place, go there, test the claim, give a verdict (under 40 s). |
| `/china-spot-video` or "make a China spot video about &lt;place&gt;" | **China spot** reels: narrated B-roll about one place in China (no reaction or verdict; the creator may not have been there), @wynnejael style, with a comment-keyword CTA (30–45 s). |

To add a new format: make a new folder in `.claude/skills/<format-name>/` with a `SKILL.md` whose description says to use it only when that format is asked for by name, and add a row here.

## Tools (use with any video)

| Call it | What it does |
|---|---|
| `/instagram-trial-reel` or "post this as a trial reel" | Posts a finished video to Instagram as a trial reel (non-followers first, manual graduation). |
| `/aliyunpan-login` or "get my files from Aliyun Drive" | Logs in to Aliyun Drive (阿里云盘) with a QR code and downloads original files of any size. |
| `/doubao-voice` or "narrate it in my voice" | Narration in Steven's cloned voice (`steven_voice`, Doubao speaker ID `S_hgDXnnfk2`). **The default narration voice.** |

Reusable scripts inside the format folders (any video can use them; paths are relative to `.claude/skills/`):

- **Transcribe / word timings:** `real-or-hype-video/scripts/wtx.py`, `real-or-hype-video/scripts/words.py` (faster-whisper)
- **Word-by-word subtitles:** `real-or-hype-video/scripts/subs.py`
- **Contact sheets of footage:** `china-spot-video/scripts/sheet.py`, `real-or-hype-video/scripts/sheet.py`, `strips.py`, `dense.py`
- **Shot boundaries in a source:** `china-spot-video/scripts/cuts.sh`
- **Voices:** Steven's Doubao clone `doubao-voice/scripts/doubao_tts.py` (default); ElevenLabs `china-spot-video/scripts/eleven.py`, `vo_take.py` (one continuous take), `voice_audition.py`, `voice_search.py`; OpenAI `real-or-hype-video/scripts/oatts.py`; Edge TTS `real-or-hype-video/scripts/tts.py`
- **Cut picture to narration, graphics, mix + master:** `china-spot-video/scripts/render_cut.py`, `graphics.py`, `finish.py`
- **Sound effects:** `real-or-hype-video/sfx/`, `china-spot-video/sfx/`, `real-or-hype-video/scripts/add_sfx.py`, `synth_sfx.py`
- **Footage:** Douyin search and download `china-spot-video/scripts/dysearch.py`, `dl_douyin.sh`; Instagram reels `china-spot-video/scripts/ig_fetch.py`
- **Study a reference reel:** `china-spot-video/scripts/study_ref.py`
- **Editable CapCut / JianYing project:** `real-or-hype-video/scripts/build_draft.py`
- **Fonts:** `china-spot-video/fonts/`, `real-or-hype-video/scripts/*.ttf`

## Keys (set in the cloud environment's settings, never in this repo)

- Doubao speech key for `openspeech.bytedance.com` (豆包语音 console, not the Ark key): Steven's voice. Saved as a network secret (header `X-Api-Key`), or `DOUBAO_SPEECH_API_KEY` locally
- `OPENAI_API_KEY`: OpenAI narration voice
- `ELEVENLABS_API_KEY`: ElevenLabs voices, music, sound effects
- `TIKHUB_API_KEY`: Douyin and Instagram footage
- `BRIGHTDATA_API_TOKEN`: finding viral clips and scraping reels
- `ARK_API_KEY`: Seedance AI video (optional)

## Footage

Share footage as a Google Drive folder set to "anyone with the link", upload it to the session, or use Aliyun Drive (`/aliyunpan-login`; the environment's network must allow `alipan.com`, `aliyundrive.com`, `aliyundrive.net` and `api.tickstep.com`). Work files go in `work/` and finished videos in `exports/` (both gitignored). Posted trial reels are hosted in `media/trial-reels/`.
