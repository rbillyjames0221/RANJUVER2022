# Engine, UI and inventory mathematics — source-derived notes

These derivations describe the imported EP7 snapshot, not a newer renderer. Paths are relative to RanSource. Use the [generated implementation index](generated/SOURCE_INDEX.md) for each complete function and its operation lines.

## Camera, view, projection and picking
- `Lib_Engine/DxCommon/DxViewPort.cpp:140–164`: camera direction is look-at minus camera origin; its length is computed by D3DXVec3Length. The view is D3DXMatrixLookAtLH and projection is D3DXMatrixPerspectiveFovLH(FOV, width/height, near, far). The coordinate convention is left-handed Direct3D, not an assumed right-handed world.
- Lines 186–213: viewport dimensions are taken from the actual back buffer; depth interval is 0 to 1.
- Lines 887–966: each frustum plane is formed from a cross product of bounding-box edge vectors, normalized; its fourth coefficient is −dot(normal, point). The order of edge vectors matters for the inward/outward plane normal.
- Lines 1102–1142: obtain the window rectangle and cursor position; reject outside positions. Set mx = cursorX − left, my = windowHeight − (cursorY − top). Interpolate from frustum corner 5 along normalized right (corner 4 − corner 5) and up (corner 7 − corner 5): target = corner5 + right × width × mx/windowWidth + up × height × my/windowHeight. This is not by itself a terrain intersection.
- Lines 1145–1186: normalize direction and up, derive right via cross(up,dir) and recompute up via cross(dir,right). At distance d, halfHeight = d tan(FOV/2), halfWidth = halfHeight × width/height. Opposite corners are origin + d dir ± halfWidth right ± halfHeight up. Return their distance (frustum cross-section diagonal).
- Lines 1189–1202: D3DXVec3Project with viewport, projection, view and supplied world matrix; if absent, world = identity.

## Animation
`Lib_Engine/Meshs/DxSkinAniControl.cpp:57–135,218–287`:
- Changing async animation preserves prior layer time and end information for blending. Advance time using elapsed × UNITANIKEY_PERSEC. When an active layer reaches its end, set its time to end minus the unit time step. The mix expires on its own time/end test.
- Under USE_ANI_QUATERNION the active layer has weight w and its previous layer has 1−w. Upper/lower layers are handled separately; the branch without this option assigns weight 1. Bone scaling uses the weighted mix. Do not substitute a generic interpolation algorithm without testing the exact quaternion and matrix conventions.

## UI rectangles, input, fades and atlas coordinates
- `Lib_Engine/GUInterface/UIControl.cpp:72–145`: local rectangle vertices derive from x, y, x+w, y+h; global position and control configuration are computed by the control methods. Align flags and parent relationships affect the final placement.
- `Lib_Engine/GUInterface/UIControlUpdate.cpp:19–59`: fade-out visible rate = max(0,1−elapsed/limit), fade-in visible rate = min(1,elapsed/limit); alpha = int(beginAlpha×rate). The state machine forces 0 and invisible at fade-out completion, 255 and visible at fade-in completion. The original arithmetic assumes a valid fade limit.
- Lines 61–91: pointer hit test uses inclusive left/right/top/bottom comparisons; message state resets, fades update, no-update controls return early, idle buttons are cleared, scroll and button bits are packed into UI messages.
- `Lib_Engine/GUInterface/InterfaceCfgXml.cpp:220–328`: for atlas dimensions Sx,Sy and source rectangle x,y,w,h, normalized UV rectangle is ((x+0.25)/Sx,(y+0.25)/Sy,w/Sx,h/Sy). Preserve the legacy quarter-pixel offset when reproducing existing UI. Controls with an exact language override the corresponding Common ID.
- `Lib_ClientUI/Interface/BasicProgressBar.cpp:22–77`: clamp the progress fraction to the supported interval, multiply the original control and texture widths by the fraction for horizontal progress; for vertical progress multiply height and texture height, and set top from bottom minus height.
- `Lib_ClientUI/Interface/MiniMap.cpp:171–225`: project camera direction to XZ; length = sqrt(dx²+dz²), substitute 0.001 if zero; theta = acos(dx/length), negate when dz>0, add π/2. Rotate the centered minimap quad using cos(−theta) and sin(−theta).

## Inventory occupancy and insertion
`Lib_Client/G-Logic/GLInventory.cpp:146–284`:
- FindPosItem checks bounds and occupancy then finds the item whose half-open rectangle contains (x,y): itemX ≤ x < itemX+sizeX, itemY ≤ y < itemY+sizeY.
- FindInsrtable tests candidate origins with Y outer loop and X inner loop. Maximum X = cellWidth−itemWidth; maximum Y = validCellY−itemHeight, or totalCellY−itemHeight if bAllLine. Returns first vacant candidate, otherwise coordinates (0,0) and FALSE.
- ValidCheckInsrt clones the barrier array and simulates successive placements, marking occupied cells in the copy. Returns whether the requested count can fit. It traverses X outer, Y inner.
- **Review candidate:** FindInsrtable iterates i<itemHeight,j<itemWidth but accesses barrier[cx+i][cy+j]; ValidCheckInsrt instead iterates i<itemWidth,j<itemHeight. The differing traversal and axis convention should be tested for non-square items, edge placements and capacity checks. This is a source-level discrepancy, not a proven runtime bug.

## Verification
This is an explanation of the inspected implementations. It does not establish active compiler defines, floating-point parity, frame timing, visual parity, or database/game-balance behavior. Use the [rendering](RENDERING.md), [gameplay calculations](GAMEPLAY_CALCULATIONS.md) and [coverage](COVERAGE.md) documents together.
