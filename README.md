# LensMind Photo Decoder Skill

LensMind Photo Decoder is a portable Codex Skill for turning photography sample images into:

- plain-language photo analysis prompts
- Visual Annotation JSON v0.4
- rendered teaching annotation images
- reusable sample-library entries
- optional Shoot Planner drafts

The goal is to help beginners understand why a photo works and how to shoot something with a similar method, without copying another creator's work.

## What This Skill Can Do

With a prepared sample image and Visual Annotation JSON, Codex can:

1. validate the JSON schema
2. fix small obvious JSON issues
3. render a teaching annotation image
4. check whether labels are readable and avoid the face
5. help decide whether the sample should enter a style library

For full automatic text analysis from an uploaded image, you need to run this skill with a vision-capable AI model or first use ChatGPT to generate the analysis and JSON using the prompts in `skill/lensmind-photo-decoder/references`.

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

3. Use the prompt in:

```text
skill/lensmind-photo-decoder/references/visual-annotation-json-v0.4.md
```

Ask ChatGPT to generate JSON for the same `image_id`.

4. Save the JSON as:

```text
annotations/portrait-1.json
```

5. Validate:

```powershell
python skill/lensmind-photo-decoder/scripts/validate_annotations.py --root "path\to\your\workspace"
```

6. Render:

```powershell
python skill/lensmind-photo-decoder/scripts/render_annotations.py --root "path\to\your\workspace"
```

The rendered image will be saved to:

```text
outputs/annotations/portrait-1-annotated.jpg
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
Use $lensmind-photo-decoder. I added portrait-1.jpg and portrait-1.json. Please validate and render it.
```

If the skill is not installed globally, you can still point Codex to the local skill path in this repo.

## What Still Requires A Vision Model

The rendering step is deterministic and local.

The first text analysis step requires a vision-capable AI model because the model must actually see the photo. If you are using ChatGPT, upload one photo and use the prompts in `references/`. If you later connect LensMind to a vision API, this same workflow can become fully automatic.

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
