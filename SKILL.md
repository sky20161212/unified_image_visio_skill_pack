---
name: unified_image_visio
description: Use when a diagram must be delivered as both a polished image and a truly editable Visio file, especially when the user expects boxes, labels, and connectors to remain easy to move or retouch in Visio instead of being flattened into a pasted image.
---

# Unified Image Visio

## Overview

`unified_image_visio` is a Visio-first delivery skill for flowcharts, architecture diagrams, and paper-style module figures.

Its rule is strict:

`one scene source -> Visio-native shapes/connectors -> export png/svg/vsdx`

Do not build a pretty image first and then fake an editable Visio file afterward.

## Use It For

- technical block diagrams
- process or workflow charts
- system architecture figures
- paper figures made of boxes, labels, arrows, and containers
- cases where the user explicitly says the Visio result must stay editable

## Hard Rules

1. The main structure must be rebuilt as Visio-native shapes, text, and connectors.
2. Do not paste the whole source image into Visio unless the user explicitly asks for that.
3. Do not deliver a `.vsdx` where arrows are just decorative line fragments if they should stay easy to reroute later.
4. If a line is meant to stay easy to tweak in Visio, prefer `dynamic_connector`.
5. If an edge needs an exact manual path, explicit elbows, or visual stubs, use `arrow_connector` with explicit `points` or use `line_segment`.
6. If PNG and VSDX differ, fix the scene and re-export. Do not explain the mismatch away.

## Editing Policy

Choose edge types intentionally:

- `dynamic_connector`: default for ordinary box-to-box flow lines that should move cleanly when the user drags shapes in Visio
- `arrow_connector`: use when you still want a normal arrow but the route matters; add `points` if the path must not auto-reroute
- `line_segment`: use for decorative strokes, bus segments, brackets, and non-connector geometry

Practical rule:

- user will likely drag boxes around later -> `dynamic_connector`
- user needs a faithful fixed route -> `arrow_connector` with explicit `points`
- line is not really a connector -> `line_segment`

## Workflow

### 1. Build one editable scene

Author one `scene.json` that contains:

- page size
- node positions and sizes
- labels
- visual styles
- connector intent

### 2. Validate before render

```powershell
python ${SKILL_DIR}\scripts\scene_validate.py <scene.json>
```

For dense diagrams, also audit module-by-module:

```powershell
python ${SKILL_DIR}\scripts\scene_audit.py <scene.json>
```

### 3. Render through Visio

```powershell
python ${SKILL_DIR}\scripts\scene_to_visio.py <scene.json> --output-dir <exports>
```

### 4. Check editability, not just appearance

Before delivery, confirm:

- boxes can be selected individually
- text can be edited directly
- ordinary flow lines are connectors, not a pasted screenshot
- moving a main node does not immediately break the whole route layout
- exported PNG still matches the intended composition

## Rework Triggers

If the user says any of the following, go back to the scene and re-export:

- “Visio 里这些框和线不好改”
- “打开以后线都散了”
- “图片看着对，但 Visio 不好编辑”
- “我一拖方框，连线就很难调”

## Key Files

- `scripts/scene_to_visio.py`: renderer
- `references/scene-schema.md`: scene contract
- `templates/visio_components.json`: supported node and edge vocabulary
- `templates/examples/basic_flow.scene.json`: starter example

## Delivery Standard

The output is only acceptable when all of these are true:

1. PNG and VSDX tell the same visual story.
2. Main boxes, labels, and connectors remain individually editable.
3. The `.vsdx` is not just an image wrapper.
4. Lines intended for later adjustment are modeled as connectors, not frozen artwork.
