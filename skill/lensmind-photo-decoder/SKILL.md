---
name: lensmind-photo-decoder
description: Analyze photography samples for LensMind and turn them into plain-language photo analysis, Visual Annotation JSON, rendered teaching annotation images, approved sample-library entries, and Shoot Planner drafts. Use when the user mentions LensMind, Photo Decoder, sample photo analysis, photography sample workflows, annotation JSON, teaching annotation images, or converting a photo analysis into a shoot plan.
---

# LensMind Photo Decoder

Use this skill to run the LensMind sample-analysis workflow:

```text
sample photo
-> plain-language photo analysis
-> Visual Annotation JSON v0.4
-> JSON validation
-> teaching annotation image
-> approved sample-library entry
-> optional Shoot Planner
```

Keep outputs practical for ordinary users and beginner photographers. Do not evaluate appearance. Do not encourage copying a photographer's work; extract reusable methods.

## Two Modes

Use Codex direct mode when the image is attached in the conversation or readable from the local workspace. In this mode, inspect the image directly, write the analysis, create Visual Annotation JSON v0.4, validate it, render the teaching image, and report the output path.

Use ChatGPT manual mode only when Codex cannot inspect the image. In that case, ask the user to run the prompts in `references/photo-analysis-workflow.md` and save the returned JSON.

## Workspace Layout

Assume a project root with this structure:

```text
samples/<type>/<image_id>.jpg
annotations/<image_id>.json
outputs/annotations/<image_id>-annotated.jpg
docs/
prompts/
```

For the current LensMind workspace, the root is:

```text
D:\Codex\Condex_Workspace
```

## Core Workflow

1. Put one image in `samples/<type>/<image_id>.jpg`.
2. If Codex can inspect the image, generate the plain-language analysis and `annotations/<image_id>.json` directly.
3. If Codex cannot inspect the image, use `references/photo-analysis-workflow.md` and `references/visual-annotation-json-v0.4.md` in ChatGPT, then save the JSON as `annotations/<image_id>.json`.
4. Run validation:

```powershell
python scripts/validate_annotations.py --root "D:\Codex\Condex_Workspace"
```

5. Fix small schema or coordinate issues if validation fails.
6. Render teaching images:

```powershell
python scripts/render_annotations.py --root "D:\Codex\Condex_Workspace"
```

7. Inspect the output image manually.
8. If it passes, update `docs/approved-sample-library.md`.

## Visual Annotation Rules

Use Visual Annotation JSON v0.4.

Required top-level fields:

- `image_id`
- `version`
- `style_summary`
- `shooting_summary`
- `annotations`
- `rendering_rules`

Annotation rules:

- At most 6 annotations.
- Use normalized `0-1` coordinates.
- Use `confidence`: `high`, `medium`, or `low`.
- Use short, plain labels on the image.
- Put longer explanation in `description`.
- Avoid arrows, labels, and boxes crossing eyes, nose, and mouth.
- Prefer labels like `视线方向`, `看向方向`, `身体方向`, `主光`, `侧前光`, `机位`, `留白`, `人物主体`.
- Avoid labels like `视觉动线` unless the user specifically wants professional wording.

Rendering rules:

- Labels use the same color family as their annotation line/box.
- The bottom style panel is appended below the image, not over the photo.
- The bottom panel shows style, palette, shooting hint, camera angle, light temperature, and framing.

## Scripts

`scripts/validate_annotations.py`

- Validates v0.4 JSON files.
- Checks `image_id` to image-file matching.
- Checks required fields, confidence enum, annotation count, and coordinate ranges.

`scripts/render_annotations.py`

- Renders every valid JSON in `annotations/`.
- Finds matching images under `samples/*/`.
- Draws arrows, points, rectangles, polygons, polylines, camera position, labels, and the bottom summary panel.

## References

Read only the needed reference:

- `references/photo-analysis-workflow.md`: ChatGPT steps for Summary, plain-language explanation, and professional analysis.
- `references/visual-annotation-json-v0.4.md`: JSON generation prompt and schema.
- `references/shoot-planner-from-photo-analysis.md`: Convert a passed analysis into a Shoot Planner.

## Acceptance Criteria

A sample passes when:

- The image and JSON filenames match the `image_id`.
- `validate_annotations.py` passes.
- `render_annotations.py` creates `<image_id>-annotated.jpg`.
- The rendered image is readable.
- Labels do not seriously obscure the face.
- The bottom panel is complete and does not cover the original image.
- The sample can be explained as a reusable shooting method.
