package com.ranonline.mobile;

import org.libsdl.app.SDLActivity;

/**
 * The official SDL3 AAR supplies SDLActivity and JNI plumbing.
 * This subclass is intentionally minimal; game auth and R2 work belong to
 * separately audited modules, never in a JavaScript bridge.
 */
public final class RanMobileActivity extends SDLActivity {
}
