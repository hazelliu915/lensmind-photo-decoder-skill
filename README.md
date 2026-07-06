# LensMind Photo Decoder Skill

LensMind Photo Decoder is a portable Codex Skill for turning photography sample images into:

- plain-language photo analysis prompts
- Visual Annotation JSON v0.4
- rendered teaching annotation images
- reusable sample-library entries
- optional Shoot Planner drafts

The goal is to help beginners understand why a photo works and how to shoot something with a similar method, without copying another creator's work.

## What This Skill Can Do

When Codex can inspect the image directly, it can run the full workflow:

1. analyze the sample image in plain language
2. create Visual Annotation JSON v0.4
3. validate the JSON schema
4. render a teaching annotation image
5. help decide whether the sample should enter a style library

When Codex cannot inspect the image, use ChatGPT manual mode. In that mode, with a prepared sample image and Visual Annotation JSON, Codex can:

1. validate the JSON schema
2. fix small obvious JSON issues
3. render a teaching annotation image
4. check whether labels are readable and avoid the face
5. help decide whether the sample should enter a style library

The local scripts are deterministic and do not include a vision model. Full automatic text analysis requires running the skill inside a vision-capable AI environment, or connecting your own app to a vision-capable API later.

## Folder Structure

```text
skill/lensmind-photo-decoder/
  SKILL.md
  agents/openai.yaml
  references/
  scripts/

workspace-template/
  samples/
  annotations/
  outputs/annotations/
  docs/approved-sample-library.md
```

## Quick Start

1. Copy `workspace-template` to your own working folder.
2. Put one image into a sample category folder:

```text
samples/portrait/portrait-1.jpg
```

3. In Codex direct mode, ask:

```text
Use $lensmind-photo-decoder. I added portrait-1.jpg. Please run the full Photo Decoder workflow: analyze, create JSON, validate, render, and tell me whether it should enter the style library.
```

If Codex cannot inspect the image, use ChatGPT manual mode:

4. Use the prompt in:

```text
skill/lensmind-photo-decoder/references/visual-annotation-json-v0.4.md
```

Ask ChatGPT to generate JSON for the same `image_id`.

5. Save the JSON as:

```text
annotations/portrait-1.json
```

6. Run one sample:

```powershell
python skill/lensmind-photo-decoder/scripts/run_photo_decoder.py portrait-1 --root "path\to\your\workspace"
```

This validates one JSON, renders one image, and writes one short report.

The report includes a compact learning analysis:

- why the photo works
- how to shoot a similar method
- light, composition, camera position, pose, color, and post-processing notes
- a short visual checklist

If Codex inspected the image directly, it can also save extra notes as:

```text
reports/portrait-1-notes.md
```

`run_photo_decoder.py` will embed those notes into the final report.

If you need separate commands:

```powershell
python skill/lensmind-photo-decoder/scripts/validate_annotations.py --root "path\to\your\workspace" --image-id portrait-1
python skill/lensmind-photo-decoder/scripts/render_annotations.py --root "path\to\your\workspace" --image-id portrait-1
```

The outputs will be saved to:

```text
reports/portrait-1-analysis.md
outputs/annotations/portrait-1-annotated.jpg
```

To skip rendering and only write the report:

```powershell
python skill/lensmind-photo-decoder/scripts/run_photo_decoder.py portrait-1 --root "path\to\your\workspace" --skip-render
```

## Use As A Codex Skill

To make Codex discover the skill automatically, copy this folder:

```text
skill/lensmind-photo-decoder
```

into your Codex skills directory.

Example:

```powershell
Copy-Item -Recurse -Force "skill\lensmind-photo-decoder" "D:\Codex\skills\lensmind-photo-decoder"
```

After that, you can ask Codex:

```text
Use $lensmind-photo-decoder. I added portrait-1.jpg and portrait-1.json. Please run Photo Decoder for portrait-1.
```

If the skill is not installed globally, you can still point Codex to the local skill path in this repo.

## What Still Requires A Vision Model

The rendering step is deterministic and local.

The first text analysis step requires a vision-capable AI model because the model must actually see the photo. In this Codex workflow, Codex can do that when the image is attached or readable from the local workspace. If you later build a LensMind app, connect the same prompts and JSON schema to a vision API so users can upload one image and receive both text analysis and the rendered teaching image.

## Recommended Workflow

For each sample, keep filenames consistent:

```text
samples/<type>/<image_id>.jpg
annotations/<image_id>.json
outputs/annotations/<image_id>-annotated.jpg
```

Example:

```text
samples/cafe/cafe-1.jpg
annotations/cafe-1.json
outputs/annotations/cafe-1-annotated.jpg
```

## JSON Version

This package uses:

```text
LensMind Visual Annotation JSON v0.4
```

The schema expects:

- `image_id`
- `version`
- `style_summary`
- `shooting_summary`
- `annotations`
- `rendering_rules`

Each annotation uses normalized `0-1` coordinates so the same JSON can be rendered on different image sizes.

## Privacy And Copyright

Do not publish private client photos, face-identifiable images, or copyrighted reference images without permission.

If you publish a GitHub repo, keep real samples out of the repo unless you have the right to share them.

## License

MIT License.
