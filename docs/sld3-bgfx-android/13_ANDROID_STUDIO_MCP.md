# Android Studio, MCP, and native game development agents

**Integration baseline: 2026-12-14.** This repository provides a local MCP server and a Python CLI for the existing SDL 3.4.22 / C++20 / Gradle / CMake Android project. It uses the official Python MCP SDK **1.29.0**. Android compilation and physical-device validation remain separate prerequisites and evidence gates.

## Which connection to use

| Connection | Purpose | Configuration |
|---|---|---|
| External agent → repo MCP server | Inspect prerequisites, plan/run native Gradle tasks, list devices, read logs | stdio; generate Codex, Cursor, or Claude client config |
| Gemini inside Android Studio → repo MCP server | Use the same repo tools from the IDE's agent | loopback Streamable HTTP; Android Studio `httpUrl` |
| External agent → official JetBrains IDE MCP server | Inspect IDE problems, run configurations, and IDE project state | optional compatible plugin; copy config from the actual IDE |
| Terminal-enabled hosted agent → repo CLI/SDK client | Use the tooling in a workspace without a connected IDE | direct CLI or MCP smoke client |

Google documents Android Studio's **MCP client** at Settings → Tools → AI → MCP Servers. That integration accepts Streamable HTTP (`httpUrl`) and SSE (`url`), and currently does not accept stdio. JetBrains' **MCP Server** exposes the IDE in the reverse direction. These are separate connections. [Google MCP client reference](https://developer.android.com/studio/gemini/add-mcp-server) · [JetBrains IDE server reference](https://www.jetbrains.com/help/idea/mcp-server.html)

## Existing build compatibility

| Component | Project baseline |
|---|---|
| SDL | **3.4.22**, exact release/source identifiers in [REFERENCES.md](REFERENCES.md) |
| Android Gradle Plugin | **8.13.2** |
| Gradle wrapper distribution | **8.13** |
| Java | Source/target **17**; full JDK runtime **17–23** for this Gradle baseline; prefer **17** or **21** |
| Android SDK | Compile/target **36**, minimum **26** |
| NDK | **28.2.13676358** |
| SDK CMake | **3.22.1**, selected by `app/build.gradle.kts` |
| Native code | C++20; **arm64-v8a** |
| MCP tooling runtime | Python **3.10+** and **mcp==1.29.0** |

The source of truth is `MobilePort/android/build.gradle.kts`, `android/app/build.gradle.kts`, `android/gradle/wrapper/gradle-wrapper.properties`, and `MobilePort/CMakeLists.txt`. The project doctor reads these files. Google's AGP 8.13 compatibility table specifies Gradle 8.13 and JDK 17 as its minimum/default; the project's NDK selection is explicit. Gradle's runtime compatibility table requires Gradle 8.14 for Java 24, so this project's Gradle 8.13 must not use Java 24 or newer. [AGP compatibility](https://developer.android.com/build/releases/agp-8-13-0-release-notes) · [Gradle Java compatibility](https://docs.gradle.org/current/userguide/compatibility.html)

Use the SDK-managed CMake version declared by the app for Android builds. The older architecture snippets in `01_ANDROID_STUDIO_CMAKE.md` are conceptual future topology; they do not override the checked-in CMake 3.22.1 build selection.

## Install the Python tool dependency

Run these commands from the repository root. A dedicated virtual environment keeps the MCP dependency separate from the game's toolchain.

Windows PowerShell:

```powershell
py -3 -m venv MobilePort/.venv
& .\MobilePort\.venv\Scripts\python.exe -m pip install -r MobilePort/mcp/requirements.txt
& .\MobilePort\.venv\Scripts\python.exe MobilePort/tools/android_devtools.py doctor
```

Linux/macOS:

```sh
python3 -m venv MobilePort/.venv
MobilePort/.venv/bin/python -m pip install -r MobilePort/mcp/requirements.txt
MobilePort/.venv/bin/python MobilePort/tools/android_devtools.py doctor
```

In the following examples, `python` means this environment's interpreter. The SDK is pinned because the server uses the v1 FastMCP API; changing to an unreviewed SDK major version is a separate integration change. [Tagged SDK documentation](https://github.com/modelcontextprotocol/python-sdk/blob/v1.29.0/README.md)

## Configure an external agent

Generate configuration on the computer that will run the server:

```sh
python MobilePort/tools/configure_mcp.py --client codex
python MobilePort/tools/configure_mcp.py --client cursor
python MobilePort/tools/configure_mcp.py --client claude
```

Use the one command matching your client. The generator prints a config with the current interpreter and checkout's absolute paths. Merge the Codex TOML block into its MCP settings, or merge the JSON server entry into the client's existing `mcpServers` configuration. Keep other server entries and user settings. It does not write or overwrite client configuration.

The config starts `MobilePort/mcp/server.py` over stdio. Use `--python` only when the server should run through a different interpreter that already has `requirements.txt` installed. Generate the config again after moving the checkout or changing virtual environments. Do not commit generated paths to Git.

## Configure Gemini inside Android Studio

1. Open **`MobilePort/android`** in Android Studio.
2. Start the repo server in a terminal on the same computer, with the **repository root** as its working directory. If Android Studio's terminal opens in `MobilePort/android`, change to the repository root first:

   ```sh
   python MobilePort/mcp/server.py --transport streamable-http --port 8765
   ```

3. Open Settings → Tools → AI → MCP Servers → **Add via JSON**, and add:

   ```json
   {
     "mcpServers": {
       "ran-android-native": {
         "httpUrl": "http://127.0.0.1:8765/mcp"
       }
     }
   }
   ```

4. Keep the server terminal running. Use `/mcp` in the IDE chat to discover tools, then call `android_status` and `android_doctor` before requesting a build.

The same JSON can be generated with `python MobilePort/tools/configure_mcp.py --client android-studio`. If using a different port, supply the same `--port` to the server and generator. The server binds to loopback; this integration does not publish the IDE or build tools to the internet.

## Operations available to the agent

| MCP tool | Direct CLI equivalent | Evidence returned |
|---|---|---|
| `android_status` | `python MobilePort/tools/android_devtools.py status` | Parsed project versions and paths |
| `android_doctor` | `python MobilePort/tools/android_devtools.py doctor` | Available/missing build prerequisites |
| `android_build_plan` | `python MobilePort/tools/android_devtools.py plan --task :app:externalNativeBuildDebug` | Exact selected task and preflight result |
| `android_run_gradle` | `python MobilePort/tools/android_devtools.py gradle --task :app:assembleDebug` | Actual process status, output, and timeout/failure result |
| `android_devices` | `python MobilePort/tools/android_devtools.py devices` | ADB device listing |
| `android_logcat` | `python MobilePort/tools/android_devtools.py logcat --serial DEVICE_SERIAL --lines 200` | Bounded device log tail |

Use an actual serial returned by `android_devices`. Supported tasks are `tasks`, `:app:assembleDebug`, `:app:externalNativeBuildDebug`, `:app:lintDebug`, and `:app:testDebugUnitTest`. The task allowlist prevents accidental release/publish/clean commands and arbitrary shell execution through the repo server. Gradle configuration itself is executable project code; invoke builds only for the intended checkout.

Inspection commands do not install dependencies. A requested Gradle build may resolve its configured wrapper distribution and ordinary dependencies over the network. The helper does not install an Android SDK, upgrade build versions, or start a device automatically.

## Resolve the current native build prerequisites

The repo's starter currently requires a full Gradle wrapper, the SDL AAR, and the selected native toolchain on the build computer. Preflight reports their actual state rather than assuming they were supplied.

- Install a full supported JDK, with both `java` and `javac`; use JDK 17 for the baseline or supported JDK 21. The pinned Gradle/AGP combination requires a runtime in the 17–23 range. Configure Android Studio's Gradle JDK and the terminal's JDK consistently.
- Use SDK Manager for Android SDK platform 36, platform-tools, NDK **28.2.13676358**, and CMake **3.22.1**. AGP 8.13's default SDK Build Tools version is 35.0.0; let the project's Gradle configuration determine it.
- Set the SDK location with the IDE-generated `MobilePort/android/local.properties` or the standard Android SDK environment variables. Keep machine-specific paths untracked.
- Supply the **SDL 3.4.22** AAR using [the dependency instructions](../../MobilePort/android/app/libs/README.md). The doctor checks its version/package contents; the release archive checksum and extracted dependency hash remain part of provenance verification.
- Generate the missing wrapper scripts/JAR with a trusted **Gradle 8.13** installation using `gradle wrapper --gradle-version 8.13 --distribution-type bin` in `MobilePort/android`, after the project's required SDK/JDK/dependencies are configured. Preserve the selected 8.13 distribution. A properties file alone is not a complete wrapper.
- Run `doctor`, then request the relevant build plan and task. bgfx's real Android libraries and rendering integration remain separate from SDL-only bootstrap compilation.

## Optional: connect the official JetBrains IDE server

For IDE inspections and run configurations in addition to the repo tools:

1. Read Android Studio's actual **Help → About** build number.
2. In Plugins, choose the official JetBrains **MCP Server** (`com.intellij.mcpServer`) only when its particular release is compatible with that Android Studio build. The Marketplace's general product label is insufficient; individual releases can exclude Android Studio. [Official plugin](https://plugins.jetbrains.com/plugin/26071-mcp-server)
3. Enable the server in its settings and use **Copy Config** / the supported manual transport configuration supplied by that installed IDE. Do not invent a port, JVM proxy classpath, or a plugin version.
4. Connect from an external agent on a host that can reach that IDE, and discover its actual tools. Typical IDE operations include file problems, project builds, and run configurations. Use project path `MobilePort/android` for its Gradle work.
5. Record the IDE build, plugin version, transport, and actual connection result. The repo's server remains usable independently of this optional bridge.

Do not add the deprecated `@jetbrains/mcp-proxy` as a new default. [Deprecated upstream proxy](https://github.com/JetBrains/mcp-jetbrains)

## Hosted workspace and validation boundaries

A hosted workspace can execute the CLI and spawn the repo MCP server if Python and the pinned SDK are available. Its `localhost` is independent of the user's computer. Repository configuration does not provide access to another machine's Android Studio, USB phone, SDK, or emulator, nor does it automatically register tools in ChatGPT's connector list.

The integration was developed for a workspace with Python/MCP available but no Android SDK/NDK, ADB, full JDK, or accelerated emulator. Re-run the doctor on each host. Report a working tool connection separately from native compilation and device results.

```sh
python -m unittest discover -s MobilePort/tests -v
python MobilePort/mcp/smoke_test.py
python MobilePort/mcp/smoke_test.py --transport streamable-http
```

The smoke tests launch the actual server and use the official SDK client. They must succeed at protocol initialization/tool discovery even when `android_doctor` reports a blocked Android environment. The dedicated CI workflow checks agent tooling and both transports; it does not build an APK or claim gameplay parity. Device rendering, native HUD interaction, Vulkan/GLES behavior, and thermal performance still require their own evidence.

**Verified at the 2026-12-14 integration checkpoint:** all 35 Python tool tests passed, and real stdio and loopback Streamable HTTP clients initialized, discovered all six tools, and called status, doctor, and build planning successfully. Both transports also confirmed that a Gradle request returned `blocked` with `executed: false` on the observed incomplete Android environment. Fixture-based prerequisite tests are not Android compilation, an attached Android Studio session, or device validation.

## Related agent workflow

[MobilePort/AGENTS.md](../../MobilePort/AGENTS.md) provides the repo-local workflow. The **RAN Android Native** personal skill, when installed, directs agents through the same project inspection, build planning, and diagnostic steps. The repository remains usable without that personal skill; current source/configuration takes precedence over remembered build versions.
