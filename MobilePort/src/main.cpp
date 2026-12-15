// Minimal SDL3 native entrypoint. No original RAN gameplay, assets or network
// protocol are ported here. Never treat this as a release-ready client.
#include <SDL3/SDL.h>
#include <SDL3/SDL_main.h>
#include <cstdint>
#include <limits>

#if RAN_ENABLE_BGFX
#include <bgfx/bgfx.h>
#include <bgfx/platform.h>
#endif

namespace {
#if RAN_ENABLE_BGFX
bool init_bgfx(SDL_Window* window, int width, int height) {
#ifdef __ANDROID__
    void* native_window = SDL_GetPointerProperty(
        SDL_GetWindowProperties(window),
        SDL_PROP_WINDOW_ANDROID_WINDOW_POINTER, nullptr);
    if (native_window == nullptr) {
        SDL_LogError(SDL_LOG_CATEGORY_APPLICATION,
                     "Android ANativeWindow unavailable; bgfx not started");
        return false;
    }
    bgfx::PlatformData data{};
    data.nwh = native_window;
    bgfx::setPlatformData(data);
#else
    SDL_LogError(SDL_LOG_CATEGORY_APPLICATION,
                 "A native bgfx window bridge is required for this host");
    return false;
#endif
    bgfx::Init init{};
    init.type = bgfx::RendererType::Count; // BGFX chooses supported backend; verify it on-device.
    init.resolution.width = static_cast<uint32_t>(width);
    init.resolution.height = static_cast<uint32_t>(height);
    init.resolution.reset = BGFX_RESET_VSYNC;
    if (!bgfx::init(init)) {
        SDL_LogError(SDL_LOG_CATEGORY_APPLICATION, "bgfx::init failed");
        return false;
    }
    SDL_Log("bgfx initialized; actual renderer type = %u",
            static_cast<unsigned>(bgfx::getRendererType()));
    return true;
}

void clear_frame(int width, int height) {
    if (width <= 0 || height <= 0) {
        return;
    }
    constexpr int maximum = std::numeric_limits<uint16_t>::max();
    const auto w = static_cast<uint16_t>(width > maximum ? maximum : width);
    const auto h = static_cast<uint16_t>(height > maximum ? maximum : height);
    bgfx::setViewRect(0, 0, 0, w, h);
    bgfx::setViewClear(0, BGFX_CLEAR_COLOR | BGFX_CLEAR_DEPTH,
                       0x111C33FF, 1.0f, 0);
    bgfx::touch(0);
    bgfx::frame();
}
#endif
} // namespace

int main(int /*argc*/, char* /*argv*/[]) {
    if (!SDL_Init(SDL_INIT_VIDEO | SDL_INIT_EVENTS | SDL_INIT_GAMEPAD)) {
        SDL_LogError(SDL_LOG_CATEGORY_APPLICATION, "SDL_Init: %s", SDL_GetError());
        return 1;
    }

    SDL_Window* window = SDL_CreateWindow(
        "RAN Mobile - SDL3 bootstrap", 1280, 720,
        SDL_WINDOW_RESIZABLE | SDL_WINDOW_HIGH_PIXEL_DENSITY);
    if (!window) {
        SDL_LogError(SDL_LOG_CATEGORY_APPLICATION, "SDL_CreateWindow: %s", SDL_GetError());
        SDL_Quit();
        return 2;
    }

    bool running = true;
    bool backgrounded = false;
    int framebuffer_width = 0;
    int framebuffer_height = 0;
    SDL_GetWindowSizeInPixels(window, &framebuffer_width, &framebuffer_height);
#if RAN_ENABLE_BGFX
    if (framebuffer_width <= 0 || framebuffer_height <= 0 ||
        !init_bgfx(window, framebuffer_width, framebuffer_height)) {
        SDL_DestroyWindow(window);
        SDL_Quit();
        return 3;
    }
#endif

    while (running) {
        SDL_Event event{};
        while (SDL_PollEvent(&event)) {
            switch (event.type) {
                case SDL_EVENT_QUIT:
                case SDL_EVENT_WINDOW_CLOSE_REQUESTED:
                    running = false;
                    break;
                case SDL_EVENT_DID_ENTER_BACKGROUND:
                    backgrounded = true;
                    break;
                case SDL_EVENT_DID_ENTER_FOREGROUND:
                    backgrounded = false;
                    break;
                case SDL_EVENT_LOW_MEMORY:
                    SDL_LogWarn(SDL_LOG_CATEGORY_APPLICATION,
                                "Low-memory event: production content eviction needed");
                    break;
                case SDL_EVENT_WINDOW_PIXEL_SIZE_CHANGED:
                    SDL_GetWindowSizeInPixels(window,
                                              &framebuffer_width, &framebuffer_height);
#if RAN_ENABLE_BGFX
                    if (framebuffer_width > 0 && framebuffer_height > 0) {
                        bgfx::reset(static_cast<uint32_t>(framebuffer_width),
                                    static_cast<uint32_t>(framebuffer_height),
                                    BGFX_RESET_VSYNC);
                    }
#endif
                    break;
                default:
                    break;
            }
        }
        if (backgrounded || framebuffer_width <= 0 || framebuffer_height <= 0) {
            SDL_Delay(80);
            continue;
        }
#if RAN_ENABLE_BGFX
        clear_frame(framebuffer_width, framebuffer_height);
#else
        // No SDL renderer: non-bgfx mode only verifies SDL/NDK event startup.
        // The empty window is intentional and is NOT a playable game.
#endif
        SDL_Delay(16);
    }
#if RAN_ENABLE_BGFX
    bgfx::shutdown();
#endif
    SDL_DestroyWindow(window);
    SDL_Quit();
    return 0;
}
