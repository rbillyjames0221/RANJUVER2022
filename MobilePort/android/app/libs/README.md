# SDL 3.4.22 Android AAR dependency

The required SDL3 version is **3.4.22**, upstream tag [`release-3.4.22`](https://github.com/libsdl-org/SDL/releases/tag/release-3.4.22).

1. Download the official [`SDL3-devel-3.4.22-android.zip`](https://github.com/libsdl-org/SDL/releases/download/release-3.4.22/SDL3-devel-3.4.22-android.zip) and verify its archive SHA-256 against [the vendor reference](../../../../docs/sld3-bgfx-android/REFERENCES.md).
2. Extract `SDL3-3.4.22.aar` and copy/rename it to **`SDL3.aar` in this directory**, matching the existing Gradle dependency path.
3. Confirm native `arm64-v8a` libraries, SDLActivity Java classes, and Prefab package/module metadata for SDL3; with Prefab enabled, CMake must resolve `SDL3::SDL3`. Keep all SDL components at 3.4.22.
4. Record the extracted AAR SHA-256 separately from the outer ZIP checksum, plus the source release/tag and actual header/runtime versions in build evidence.

If building the AAR from source, use exactly `release-3.4.22`. The local name `SDL3.aar` does not itself enforce the version; dependency verification must do that. The AAR is deliberately ignored from Git. Do not place Windows SDL DLLs or the old RAN DLLs here. Android compilation and device validation remain pending.
