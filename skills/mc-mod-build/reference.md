# Mod Reference: Version Pins, Catalog Contract & Platform Gotchas

## 1. Starter Version Pins (For New Mods)

For existing repositories, treat the project's own `gradle.properties` / `libs.versions.toml` as the source of truth unless upgrading. Use these pins when scaffolding a new mod or fixing broken toolchains:

### Minecraft 1.21.1
- **Toolchain:** JDK 21, Gradle `8.10` / `8.11` (with Loom), ModDevGradle `2.0.146`, Architectury Loom `1.9.2`, `pack_format` `34`
- **Kotlin:** Kotlin `2.1.20`, KFF `5.8.0`, FLK `1.13.2+kotlin.2.1.20`
- **Loaders & APIs:** NeoForge `21.1.209`, Fabric Loader `0.16.14`, Fabric API `0.116.17+1.21.1`
- **Libraries:** Cloth Config `15.0.140`, Mod Menu `11.0.4`, Patchouli `1.21.1-93-*`

### Minecraft 26.3
- **Toolchain:** JDK 25, Gradle **`9.7.0`** (strictly `9.7.0`, not `9.7`), Loom `1.18.4`
- **Kotlin:** Kotlin `2.4.0`, KFF `6.4.0`, FLK `1.14.2+kotlin.2.4.21`
- **Loaders & APIs:** NeoForge `26.3.0.76`, Fabric Loader `0.19.5`, Fabric API `0.162.0+26.3`
- **Libraries:** Cloth Config `26.3.159`, Mod Menu `21.0.0`
- **26.3 Gradle rules:** No Parchment; do **not** add the Foojay toolchain resolver; declare Loom dependencies with `implementation` (no `mappings` block). Item models require `assets/<mod_id>/items/<id>.json`.

## 2. Portfolio Catalog Site Contract (`cutaway/minecraft_mods`)

The catalog site automatically scrapes mod repositories according to these rules:

- **Repository naming:** The GitHub repository name must end with `mod` (e.g., `example-mod`) to be indexed.
- **README formatting (`README.md` and `README.ru.md`):**
  - Start with `# <Mod Display Name>` (the first H1 becomes the card title).
  - Put a cross-language link line containing `README` (e.g., `**[English](README.md)** · **[Русский](README.ru.md)**`) and any badges/images above the first paragraph.
  - The **first prose paragraph** after the heading/switcher/images becomes the card summary on the site — keep it clear, standalone, and mention supported loaders and Minecraft versions in the README text.
- **Nexus link:** Controlled on the catalog site via `NEXUS_PAGES` (if a Nexus page is created for a mod, remind the owner to add its Nexus ID to the site catalog).
- **Release assets & notes:**
  - Tag each target release as `minecraft-<mc_version>-<loader>` (e.g., `minecraft-26.3-fabric`, `minecraft-1.21.1-neoforge`) and overwrite it when releasing updates.
  - Attach **`all-jars.zip`** alongside the `.jar` files for the site's "download all" button.
  - If dependency jars are included in the release alongside the mod jar, list them in a Markdown table in the release body and mark the mod's row with `this mod` (or `this compat` / `this port` / `this addon`) so the parser separates the mod jar from dependencies.

## 3. Cross-Loader & Platform Gotchas

- **Client-only mods on servers:** Setting `"environment": "client"` in `fabric.mod.json` prevents Fabric from loading the mod on dedicated servers, while NeoForge still loads the mod entrypoint on servers — guard client event subscribers and screens with `Dist.CLIENT` (`FMLEnvironment.dist` / `@EventBusSubscriber(..., Dist.CLIENT)`).
- **Config split & Mods config screen:**
  - Keep visual/HUD/audio preferences in a **client config**, and gameplay/balance/synced settings in a **server or common config** so dedicated servers and multiplayer clients stay in sync.
  - On **NeoForge**, expose the settings UI through NeoForge's built-in Mods screen config extension point.
  - On **Fabric**, register the config screen via **Mod Menu** (paired with Cloth Config or the mod's chosen config UI library).
- **Key bindings:** `KeyMapping.isUnbound()` is shared across loaders; `getKey()` is NeoForge-specific.
- **Mixin remapping:** On Fabric with intermediary mappings, verify that Mixin targets resolve into the refmap (never force `remap = false` on vanilla Minecraft methods, or the build will log `Scanned 0 target(s)`).