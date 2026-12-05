# RanClient original XML UI rectangle inspector — playable executable preview

Implemented in RanGodot/scripts/legacy_ui_inspector.gd, registered as the
LegacyUIInspector autoload; press **F8** in the Godot preview. The browser
lists the original 36 XMLList layout sources, draws up to 900 decoded raw
CONTROL rectangles for the selected file, filters control IDs, and shows
the selected control's locale, source, texture and UV metadata.

The inspector is not a replacement for original GUI event dispatch:
- original WINDOW_POS may be parent-relative, not final screen coordinates
- original WINDOW_ALIGN/WINDOW_CHANGE semantics are not inferred
- texture atlas cuts/legacy alpha and drawable UIs require import+parity
- tab focus, stack order, drag, skills, inventory actions and networking are
  NOT connected to the original C++ handlers
- absolute geometry can overlap; raw outliers are reported instead of hidden

Current source data comes from RanPort/Converters/ui.py, which decoded
6,891 CONTROL records / 36 layouts in the original RanClient corpus CI.
A Godot headless smoke asserts the layout and rect browser can be opened.
This is a testable engineering inspection surface, NOT functional game GUI.
