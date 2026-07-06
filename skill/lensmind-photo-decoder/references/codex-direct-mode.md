# Codex Direct Mode

Use this mode when Codex can inspect the image attachment or local image file.

User request example:

```text
Use $lensmind-photo-decoder. I added portrait-3.jpg. Please run the full Photo Decoder workflow.
```

Codex should:

1. Locate the image under `samples/*/<image_id>.jpg`.
2. Inspect the image directly.
3. Write a short plain-language analysis:
   - one-sentence style summary
   - why it looks good
   - where the subject stands
   - where the photographer stands
   - light direction, light quality, and light temperature
   - camera angle and framing
   - pose and guidance
   - color and post-processing direction
4. Create `annotations/<image_id>.json` using Visual Annotation JSON v0.4.
5. Run `scripts/validate_annotations.py`.
6. Fix obvious JSON schema or coordinate issues.
7. Run `scripts/render_annotations.py`.
8. Inspect the rendered image.
9. Report:
   - analysis summary
   - JSON path
   - rendered image path
   - whether it should enter the style library

Do not ask the user to run ChatGPT manually unless Codex cannot inspect the image.
