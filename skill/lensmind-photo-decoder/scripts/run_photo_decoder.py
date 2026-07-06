import argparse
import json
import subprocess
import sys
from pathlib import Path


def find_image(samples_dir, image_id):
    for directory in samples_dir.iterdir():
        if not directory.is_dir():
            continue
        for ext in (".jpg", ".jpeg", ".png", ".webp"):
            candidate = directory / f"{image_id}{ext}"
            if candidate.exists():
                return candidate
    return None


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write_report(root, image_id, image_path, json_path, output_path):
    data = load_json(json_path)
    reports_dir = root / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    report_path = reports_dir / f"{image_id}-analysis.md"

    style = data.get("style_summary", {})
    shooting = data.get("shooting_summary", {})
    annotations = data.get("annotations", [])
    palette = style.get("palette", [])
    colors = " / ".join(
        f"{item.get('name', '')} {item.get('hex', '')}".strip()
        for item in palette
        if isinstance(item, dict)
    )
    key_points = []
    for item in annotations[:6]:
        label = item.get("label", "")
        description = item.get("description", "")
        if label or description:
            key_points.append(f"- {label}: {description}".strip())

    text = f"""# {image_id} Photo Decoder Report

## Summary

{style.get("label", "未命名风格")}

{style.get("description", "")}

## How To Shoot

{style.get("shooting_hint", "")}

## Basic Shooting Notes

- camera angle: {shooting.get("camera_angle", "")}
- framing: {shooting.get("framing", "")}
- camera distance: {shooting.get("camera_distance", "")}
- light temperature: {shooting.get("light_temperature", "")}
- light quality: {shooting.get("light_quality", "")}
- lens feel: {shooting.get("lens_feel", "")}
- main colors: {colors}

## Key Annotations

{chr(10).join(key_points)}

## Files

- image: {image_path}
- json: {json_path}
- annotated image: {output_path}

## Visual Check

- face overlap: pending manual check
- bottom panel: pending manual check
- labels readable: pending manual check
"""
    report_path.write_text(text, encoding="utf-8")
    return report_path


def run(cmd):
    completed = subprocess.run(cmd, check=False, text=True)
    if completed.returncode != 0:
        raise SystemExit(completed.returncode)


def main():
    parser = argparse.ArgumentParser(description="Run one LensMind Photo Decoder sample.")
    parser.add_argument("image_id", help="Sample image_id, for example portrait-3.")
    parser.add_argument("--root", default=".", help="LensMind workspace root.")
    parser.add_argument("--skip-render", action="store_true", help="Only validate and write the text report.")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    image_path = find_image(root / "samples", args.image_id)
    json_path = root / "annotations" / f"{args.image_id}.json"
    output_path = root / "outputs" / "annotations" / f"{args.image_id}-annotated.jpg"

    if image_path is None:
        raise SystemExit(f"Image not found for image_id={args.image_id}")
    if not json_path.exists():
        raise SystemExit(f"JSON not found: {json_path}")

    script_dir = Path(__file__).resolve().parent
    python = sys.executable
    run([python, str(script_dir / "validate_annotations.py"), "--root", str(root), "--image-id", args.image_id])
    if not args.skip_render:
        run([python, str(script_dir / "render_annotations.py"), "--root", str(root), "--image-id", args.image_id])

    report_path = write_report(root, args.image_id, image_path, json_path, output_path if output_path.exists() else "")
    print(f"report: {report_path}")
    if output_path.exists():
        print(f"annotated: {output_path}")


if __name__ == "__main__":
    main()
