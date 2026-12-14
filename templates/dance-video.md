# Template: Face-Locked Dance Video (9:16, 15s)

For image-to-video models with identity reference (Seedance, Kling Motion Control, MiniMax H3).

## Fill-in template

```text
[Subject] The same person as the reference image, face and hairstyle unchanged,
wearing {outfit}. Full body in frame, head to shoes visible.
[Scene] {location}, {lighting}, clean background, no readable text or logos.
[Action] 0-5s: {beat 1}. 5-10s: {beat 2}. 10-15s: {beat 3}.
Each beat is a distinct move; smooth transitions, on the beat.
[Camera] Fixed full-body shot, slight handheld feel, no zoom, no cuts.
[Style] Photorealistic, natural skin, calm expression, mouth closed,
at most a faint smile. 9:16, 15 seconds.
[Negative] No extra limbs, no warped hands, no face drift, no text, no watermark.
```

## Notes

- Give every segment a different action phrase; repeating one phrase causes looped motion.
- Keep hands empty — props in hands are the most common deformation source.
- If the model caps at 10s, generate two anchored segments and splice on the end frame.
