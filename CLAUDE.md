# This repo: video formats and tools

This is a general video repo, not one series. Each format (`real-or-hype-video`, `china-spot-video`) and each tool (`instagram-trial-reel`, `aliyunpan-login`) is a separate skill in `.claude/skills/`, listed in `README.md`.

- **No format is the default.** Use a format skill only when the user calls it by name (its slash command, or "Real or Hype video", "China spot video"). Never apply a format's structure, sting, verdict, hook style, length or CTA to a video the user didn't ask to be in that format.
- **A video request that names no format** (narrate this clip, cut these shots, add subtitles, make a reel about X): do what was asked, reusing the scripts listed in `README.md`. If the shape of the video isn't clear, ask the user which format they want, or whether it's a one-off.
- **Tools work with any video:** posting (`instagram-trial-reel`), downloading footage (`aliyunpan-login`, the Douyin/Instagram scripts), voices, subtitles, sound effects.
- **New format:** a new folder in `.claude/skills/<name>/` with a `SKILL.md` whose description says to use it only when that format is called by name; add it to `README.md`.
- Keys live in the environment settings, never in the repo. Work files go in `work/`, finished videos in `exports/` (both gitignored).
