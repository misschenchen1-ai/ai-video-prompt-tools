#!/usr/bin/env python3
"""Assemble structured fields into a model-ready AI video prompt.

Example:
    python3 prompt_formatter.py \
        --subject "young woman in a beige trench coat" \
        --scene "city street at golden hour, bokeh lights" \
        --action "breeze lifts her hair, she glances at camera" \
        --camera "medium close-up, slow drift right, 85mm" \
        --style "photorealistic, Kodak film look" \
        --duration 5 --aspect 9:16
"""
import argparse
import json
import sys

LAYERS = ["subject", "scene", "action", "camera", "style"]


def build_prompt(fields: dict) -> str:
    parts = []
    for layer in LAYERS:
        value = (fields.get(layer) or "").strip()
        if value:
            parts.append(f"[{layer.capitalize()}] {value.rstrip('.')}.")
    meta = []
    if fields.get("aspect"):
        meta.append(f"{fields['aspect']} aspect ratio")
    if fields.get("duration"):
        meta.append(f"{fields['duration']} seconds")
    if meta:
        parts.append(", ".join(meta).capitalize() + ".")
    if fields.get("negative"):
        parts.append(f"[Negative] {fields['negative'].strip().rstrip('.')}.")
    return " ".join(parts)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    for layer in LAYERS:
        parser.add_argument(f"--{layer}", default="")
    parser.add_argument("--negative", default="")
    parser.add_argument("--duration", type=int, default=None)
    parser.add_argument("--aspect", default="")
    parser.add_argument("--json", action="store_true", help="emit JSON")
    args = parser.parse_args(argv)

    fields = vars(args)
    prompt = build_prompt(fields)
    if not prompt:
        parser.error("provide at least one of --subject/--scene/--action")
    if args.json:
        print(json.dumps({"prompt": prompt, "fields": fields}, ensure_ascii=False, indent=2))
    else:
        print(prompt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
