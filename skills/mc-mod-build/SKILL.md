---
name: mc-mod-build
description: "Develop, build, test, and package Minecraft mods for 1.21.1 and 26.3 (Fabric and NeoForge). Use when creating, updating, debugging, or preparing releases and README metadata for any mod repository."
---

# Minecraft Mod Development & Build

Run mod builds, git commands, and Gradle tasks against the specific mod repository (or its version subdirectory, such as `versions/26.3`). Put any external test stands, temporary files, or downloads in the workspace's shared temp directory rather than inside the mod repo or the OS temp drive. Use Gradle directly for builds and test runs — do not open or launch through Prism Launcher.

## Defaults & Tech Stack

- **Search before building:** Before starting a new standalone mod, check if a similar mod already exists on Modrinth, CurseForge, NexusMods, GitHub, and GitLab.
- **Target versions & loaders:** New standalone mods target **Minecraft 1.21.1 and 26.3** for both **Fabric and NeoForge**, with **Fabric 26.3** as the priority target. Addons, fixes, and compatibility mods match their parent mod's supported versions and loaders. Do not port older mods unless requested.
- **Language:** Write new mod logic in **Kotlin**, using **Fabric Language Kotlin (FLK)** on Fabric and **Kotlin for Forge (KFF)** on NeoForge. Leave existing Java code in Java unless asked to rewrite it; keep Mixins in Java when Loom's mixin processor fails to remap a Kotlin target.
- **Multiplayer readiness:** Every mod must work cleanly in multiplayer. Isolate client-only rendering/input code from server execution and synchronize state over network packets properly.
- **Config & in-game UI:** If the mod has any configurable behavior, expose it through proper config files (split into client vs. server/common configs according to what each setting controls) and wire an **in-game config screen** (NeoForge's built-in Mods config button; **Mod Menu** + a config screen library such as Cloth Config on Fabric).
- **In-game documentation:** For non-trivial content or mechanics mods, add an in-game guide book using **Patchouli** or **Modonomicon** (depending on what supports the target Minecraft version).
- **Mod icon:** Include a proper mod icon both in the repository and packaged inside the built `.jar` (wired in `fabric.mod.json` and `neoforge.mods.toml`).

## Build & Verification Order

1. **Build:**
   - On **1.21.1**: run `.\gradlew.bat build --stacktrace` (or `gradle build` if no wrapper).
   - On **1.20.1**: run `-b logic.gradle test` first (if present), then `build`.
   - On **26.3**: run from `versions/26.3` (or the repo root if single-version) with Gradle `9.7.0` and JDK 25.
2. **Client check:** Run `runClient` (or `:fabric:runClient`) until the game reaches the main menu, then close cleanly.
3. **Server check:** Run `runServer --nogui` until `Done` appears (on 26.3 the server port is `25567`), then stop it. Even client-focused mods must not crash a dedicated server.
4. **Windows memory safeguard:** If Gradle fails near ~7 GB RAM with `Native memory allocation (malloc) failed`, stop stale Gradle/Kotlin daemons with `gradle --stop` (using the same `GRADLE_USER_HOME`) and run with `--no-daemon`.

Do not give the user a locally built `.jar` as the final playable build — the user tests the build published through GitHub Releases. Keep secrets out of repository files, build logs, and release artifacts.

## Releases & Catalog Compatibility

- **Rolling per-target releases:** Mod releases are **updated/overwritten in place**, not accumulated per version number. Maintain exactly one release per supported `(Minecraft version × loader)` combination, tagged **`minecraft-<mc_version>-<loader>`**, always holding the latest build.
- **Artifact packaging:** Name mod jars `<mod_id>-<loader>-<mc_version>-<mod_version>.jar`, keep `-sources` and `-javadoc` out of player jar lists, and bundle release jars into **`all-jars.zip`** per release.
- **Distribution pipelines:** Ensure the repository has the release pipeline for GitHub Releases (and NexusMods where applicable). Never upload mod packages to McnCDN from a mod repository (CDN publishing belongs in the modpack/distribution pipeline via the `mcns-cdn` skill).
- **Site catalog contract:** The portfolio catalog parses repositories ending in `mod`, `README.md` / `README.ru.md` headers, and GitHub About metadata. Follow the exact formatting rules in `reference.md`.

For starter version pins, catalog parser details, and 1.21.1 / 26.3 platform gotchas, read [reference.md](reference.md).