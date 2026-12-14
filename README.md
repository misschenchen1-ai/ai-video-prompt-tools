# AI Video Prompt Tools

Open-source tools and templates for AI video prompt workflows — structured, reusable prompts for text-to-video and image-to-video generation (Seedance, Kling, Veo, MiniMax H3, Wan and similar models).

## Why structured prompts?

Video models respond far better to prompts that separate **who**, **where**, **what happens**, **how the camera moves**, and **how it should look and sound** than to a single descriptive paragraph. This repo collects field-tested prompt structures, ready-to-fill templates, and a small formatter that turns structured fields into a clean, model-ready prompt.

## Prompt structure

Every template in this repo follows the same five-layer structure:

| Layer | Purpose | Example |
|---|---|---|
| 1. Subject | Who/what, identity lock | "the same young woman as the reference image, face unchanged" |
| 2. Scene | Place, time, light | "rainy alley at dusk, warm shop-window light" |
| 3. Action beats | Timed, observable actions | "0-3s walks toward camera; 3-6s turns and smiles" |
| 4. Camera | Shot size, movement, lens | "medium shot, slow push-in, 50mm, shallow depth of field" |
| 5. Style & audio | Look, mood, sound | "photorealistic, soft film grain; ambient rain, no dialogue" |

Rules of thumb:

- One camera movement per shot; cut instead of stacking moves.
- Describe actions you can see, not emotions you infer.
- Lock identity explicitly when using a reference image.
- State duration and aspect ratio; most models default to ~5-10s, 16:9.
- Keep negative prompts short and specific (extra fingers, warped hands, text artifacts).

## Contents

- `templates/dance-video.md` — face-locked dance clip template (9:16, 15s)
- `templates/pov-video.md` — first-person POV template with head-movement lock
- `templates/aesthetic-portrait.md` — golden-hour aesthetic portrait / micro-motion template
- `tools/prompt_formatter.py` — CLI that assembles structured fields into a final prompt

## Quick start

```bash
python3 tools/prompt_formatter.py \
  --subject "young woman in a beige trench coat" \
  --scene "city street at golden hour, bokeh lights" \
  --action "breeze lifts her hair, she glances at camera" \
  --camera "medium close-up, slow drift right, 85mm" \
  --style "photorealistic, Kodak film look" \
  --duration 5 --aspect 9:16
```

## License

MIT
