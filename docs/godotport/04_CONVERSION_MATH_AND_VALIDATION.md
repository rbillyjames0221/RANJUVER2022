# Exact conversion mathematics and numerical parity requirements

**Never equate a 3D basis change with swapping a single position component in all fields.** Determine every original convention from source+fixtures. DxViewPort::SetViewTrans uses D3DXMatrixLookAtLH and SetProjection uses D3DXMatrixPerspectiveFovLH (Lib_Engine/DxCommon/DxViewPort.cpp:140–164); Godot uses a right-handed, Y-up coordinate system with Camera3D looking along -Z. A canonical **proposed** conversion for LH X-right/Y-up/Z-forward → Godot RH X-right/Y-up/-Z-forward is C = diag(1,1,-1) in 3D; validate RAN world forward and editor exports before adopting it.

## Vectors, transforms, triangles

- **Positions:** p_g = s C p_l + origin, with explicit units-per-meter factor s; do not assume game units are meters.
- **Directions:** d_g = normalize(C d_l); no translation or scale.
- **Rotation/linear transform:** A_g = C A_l C^-1; translation t_g = s C t_l + origin. For homogeneous transforms T_g = H T_l H^-1 where H=diag(s,s,-s,1) only for consistent scale conventions; translating scene origin may require an additional transformation.
- **Normals:** n_g = normalize((A_g^-1)^T n_l) if n_l has first been expressed in the correct input basis; for pure orthogonal C, C n_l. Validate negative scales, tangent parity, normal map green-channel convention and determinant.
- **Winding:** det(C)=-1. Reflecting vertices reverses handedness; if preserving front-face and normal orientation, reverse each triangle winding (i0,i1,i2) → (i0,i2,i1) **subject to importer culling conventions**.
- **Skinning:** bind, inverse bind, animation transforms, mesh geometry, sockets and physics shape transforms must all use the *same* basis/unit mapping. Validate B_g B_g^-1≈I, and skinned vertex vs original sample at multiple frames.
- **Matrices:** source D3DX/CPU and HLSL/shader transpose paths differ. Verify algebraic row-vs-column action and storage separately; don't blindly transpose every matrix.
- **Quaternions:** decode original component ordering and handedness; best convert rotation matrix via C R C^-1 then extract normalized quaternion with sign continuity. For adjacent frames enforce dot(q_i,q_(i+1)) ≥ 0 (negate one quaternion if needed). Preserve original interpolation rules; do not claim generic SLERP matches legacy layers.

## Camera, projection and picking

- Source: view = LookAtLH(from,lookAt,up); projection = PerspectiveFovLH(FOV,width/height,near,far). Test equal FOV and aspect plus screen-coordinate and clip-space depth conventions, Godot camera projection, near/far and world-origin shifts.
- DxViewPort.cpp:1102–1142 constructs mouse ray from window-relative X and vertically inverted Y, frustum corner 5 plus normalized right/up and width/height factors. Preserve hit tests and decide between exact reproduction and Godot Camera3D.project_ray_origin/project_ray_normal after coordinate proof.
- DxViewPort frustum cross-section uses at distance d: halfHeight=d*tan(FOV/2), halfWidth=halfHeight*(width/height); geometry must be unit-consistent.
- Minimap MiniMap.cpp:171–225 uses projected camera XZ, sqrt(dx²+dz²), acos(dx/len), conditional sign and +pi/2; test camera orientation after the Z reflection instead of carrying the legacy theta formula unchanged.

## Animation, timing, particles

- Legacy DxSkinAniControl.cpp updates key age approximately by elapsed_seconds * UNITANIKEY_PERSEC; take the **actual constant** and convert key number to seconds by time_sec = keys / UNITANIKEY_PERSEC. Do not assume 30 or 60 FPS.
- Keep upper/lower animation layer weights, blend window, previous layer times, attack event instants and end-clamping behavior; the USE_ANI_QUATERNION branch gives active weight w, previous layer 1-w, other branch can assign weight 1.
- Particles/effects: translate lifetime and spawn rate in seconds, orientation spaces, offsets and velocity distributions; compare deterministic seeds or distributions rather than one random frame.
- Weather element damage multipliers are **gameplay values**, not visual weather parameters: never alter authoritative combat when replacing rain, snow, wind, sky or shaders.

## Texture and UI UV math

InterfaceCfgXml.cpp:220–328: with source atlas size Sx,Sy and rectangle x,y,w,h:
u0=(x+0.25)/Sx; v0=(y+0.25)/Sy; du=w/Sx; dv=h/Sy.
The 0.25 legacy offset is **verified source behavior**, not a recommended universal Godot sampling offset. Godot import filtering, mipmap, texel centers, pixel snapping, normal textures and atlas bleeding need their own tests. UI rectangle is local (x,y,x+w,y+h) plus inherited/global alignment.

Progress gauge: horizontal displayedWidth = clamp(f,0,1) * originalWidth (same factor for source texture); vertical height = clamp(f,0,1)*originalHeight, anchored from bottom as in BasicProgressBar.cpp. UI fade: out rate=max(0,1-elapsed/limit), in rate=min(1,elapsed/limit), alpha=int(beginAlpha*rate); source completes visibility at endpoints; protect zero limit and compare rounding.

## Inventory math and combat math are not renderer math

GLInventory.cpp:146–284 has item occupancy [x,x+w) × [y,y+h); insertion Y-outer/X-inner and first-free candidate, bounds from grid width/height. The authored source review notes an inconsistent axis loop in FindInsrtable vs ValidCheckInsrt for non-square items. Do NOT 'fix' it while migrating without a failing original fixture and server compatibility decision.

Combat/EXP/HP formulas and conversion test vectors are in [09_GAMEPLAY_CALCULATIONS_AND_TEST_VECTORS](09_GAMEPLAY_CALCULATIONS_AND_TEST_VECTORS.md). Preserve int truncation, WORD/unsigned wrap risk, clamps, configuration and compile-time variants.

## Golden tests required

| Test | Fixture / expected evidence |
|---|---|
| Handedness | cube + directional arrows, triangle winding, normals, mirrored tangent |
| Camera | near/far screen projections and identical world picks across aspect ratios |
| Skeleton | bind pose, weighted vertices, attachment/socket alignment, 2–4 animation samples and blends |
| Character | armor, weapons, pet, vehicle equipment with same IDs and transformations |
| Map | landmarks, 4 corners, terrain heights, collision boundaries, nav links, minimap axes |
| Effects | particles, cloth, weather, alpha, water/refraction, fog and render order at golden times |
| UI | per-ID atlas slice and localization override; 16:9/21:9/mobile input bounds |
| Numerics | float/int arithmetic and rounding, invalid bytes, extreme values, zero division handling |

Each test stores source hash, converter hash/version, original trace or screenshot, Godot trace or screenshot, tolerance justification and result. Default **BLOCKED** where byte-level fixture or baseline is unavailable.

Primary original sources: [ENGINE_UI_MATH](../codebase/ENGINE_UI_MATH.md), [RENDERING](../codebase/RENDERING.md), [GAMEPLAY_CALCULATIONS](../codebase/GAMEPLAY_CALCULATIONS.md).
