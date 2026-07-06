# Quick Rules

Read this file for daily sample runs. Read full references only when schema changes or validation fails.

## Daily Command

```powershell
python scripts/run_photo_decoder.py portrait-3 --root "D:\Codex\Condex_Workspace"
```

This validates one JSON, renders one teaching image, and writes one report.

If Codex inspected the image directly, first write compact notes to:

```text
reports/<image_id>-notes.md
```

The runner automatically embeds that file into the final report.

## Required JSON Fields

Top level: `image_id`, `version`, `style_summary`, `shooting_summary`, `annotations`, `rendering_rules`.

Each annotation: `id`, `type`, `category`, `label`, `description`, `confidence`, `coordinates`.

## Allowed Values

- `confidence`: `high`, `medium`, `low`
- `type`: `arrow`, `point`, `line`, `rect`, `polygon`, `polyline`, `camera_position`
- common `category`: `light_direction`, `subject_position`, `camera_position`, `composition_line`, `negative_space`, `pose_direction`

## Coordinates

All coordinates use normalized `0-1` values.

- `arrow`: `from`, `to`
- `rect`: `x`, `y`, `width`, `height`
- `line` / `polygon` / `polyline`: `points`
- `point` / `camera_position`: `x`, `y`
- `camera_position`: optional `target`

## Visual Checklist

```text
visual check: pass / revise
- face overlap: pass / revise
- bottom panel: pass / revise
- labels readable: pass / revise
- arrows understandable: pass / revise
- style summary useful: pass / revise
```

## Output Files

- report: `reports/<image_id>-analysis.md`
- optional notes: `reports/<image_id>-notes.md`
- json: `annotations/<image_id>.json`
- annotated image: `outputs/annotations/<image_id>-annotated.jpg`
