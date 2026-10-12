# Repository guidelines

## Purpose and layout

This repository contains the SuperSkeletor Blender add-on for S3O-style
hierarchies and SpringRTS/Recoil/Beyond All Reason animation exports.

- `SuperSkeletor.py` is the single-file Blender add-on: UI/export integration
  plus the Blender-independent BOS-header renderer
  (`render_bos_animation` and helpers, between the
  `BOS animation renderer` marker comments).
- `s3o_import.py` is the S3O importer.
- `skeletorscript.py` is the deprecated predecessor kept for reference only.
  Do not add features to it or use it as the implementation target unless a
  task explicitly concerns legacy behavior.
- `tests/` covers code that can run without Blender.
- `Skeletor_User_Documentation.md` is the complete user guide; keep the
  README concise and link to it for detailed workflow documentation.
- `.blend`, `.glb`, `.gif`, and `images/` are example/reference assets. Do
  not replace, re-encode, or delete them unless the change explicitly calls
  for it.

## Development conventions

- Keep the add-on installable as a single file: `SuperSkeletor.py` must not
  depend on sibling modules.
- Keep the BOS renderer section free of `bpy`/`mathutils` usage so it stays
  testable without Blender. Keep `bpy` sampling, UI, registration, and
  filesystem integration outside that section.
- Preserve compatibility with Blender's legacy Actions and Blender 5+ slotted
  Actions when editing action or F-Curve handling.
- Follow the surrounding Python style. Existing add-on code uses tabs for
  indentation; do not perform broad whitespace-only rewrites.
- BOS output is public, include-ready generated code. Preserve its
  Action-specific namespace, documented configuration macros, and stable
  formatting unless intentionally changing the output contract.
- Sanitize user-provided action names before using them in generated BOS
  identifiers or filenames.
- Avoid unrelated cleanup and do not overwrite or remove untracked user
  assets.

## Testing and validation

Run the pure-Python test suite after changing the BOS renderer or its
callers (`tests/conftest.py` stubs `bpy`/`mathutils` so `SuperSkeletor.py`
imports without Blender):

```powershell
pytest -q
```

- Add or update regression tests in `tests/test_bos_animation.py` for any
  changed generated BOS behavior.
- Test output by asserting the generated text and behavior, rather than
  requiring Blender in the automated suite.
- For Blender-facing changes, validate in a supported Blender version when
  available: enable the add-on, create or load an armature/action, and check
  the relevant BOS/LUS export. State clearly when this manual validation was
  not possible.

## Documentation and compatibility

- Keep export terminology and file naming consistent with the README and user
  documentation: BOS includes are `.h`, LUS exports are `.lua`, and LUS Tween
  exports end in `_tween.lua`.
- Preserve the documented 30 FPS requirement for BOS exports unless both the
  renderer and documentation are deliberately updated together.
- Do not introduce deprecated global BOS configuration names or old GLTF axis
  remapping flags; use the existing per-Action configuration model.
