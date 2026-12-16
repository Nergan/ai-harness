# kidou-config.yml — полный справочник

## Содержание
- Ключи верхнего уровня
- `jar` — ядро сервера (все типы)
- `plugin-manager` и `mod-manager`
- Настройки запуска (свойства JVM и переменные окружения)

## Ключи верхнего уровня

```yaml
version: 4                 # служебный, не трогать
jar: { ... }               # ядро сервера
plugin-manager: { ... }
mod-manager: { ... }
cache-stale-time: 3        # дней; неиспользуемые файлы кэша старше этого удаляются
```

Если файла нет, Kidou создаёт его из шаблона (`jar.type: file` с несуществующим путём) — старт после этого остановится, пока не впишешь своё ядро.

## `jar` — ядро сервера

Общие ключи:

| Ключ | Что это |
|---|---|
| `type` | тип ядра (таблица ниже); по умолчанию `file` |
| `version` | версия Minecraft, строкой в кавычках |
| `build` | закрепить сборку ядра (смысл зависит от типа); без него — последняя стабильная |
| `project` | проект/вариант ядра (для `paper`, `mohist`, `arclight`) |
| `path` | путь к файлу (`file`) или URL (`direct`/`url`) |
| `server-type` | `paper` или `spigot` — какие плагины принимать (см. ниже) |
| `run-as-process` | `true`/`false` — запускать ядро отдельным процессом |
| `ignore-hash` | `true` — не сверять SHA-256 скачанного ядра (`paper`, `mohist`) |
| `forge-version`, `neo-forge-version` | выбрать сборку Mohist по версии Forge/NeoForge внутри неё |

Типы:

| `type` | Нужно | `build` | По умолчанию процесс | Пример |
|---|---|---|---|---|
| `paper` | `version` | номер билда Paper | нет | `type: paper`, `version: "1.21.4"` |
| `fabric` | `version` | версия Fabric loader | нет | `type: fabric`, `version: "1.21.1"` |
| `quilt` | `version` | — (последний loader) | да | `type: quilt`, `version: "1.21.1"` |
| `forge` | `version` | версия Forge (иначе recommended/latest) | да | `type: forge`, `version: "1.20.1"` |
| `neoforge` | `version` | версия NeoForge | да | `type: neoforge`, `version: "1.21.1"` |
| `mohist` | `version` | номер билда | да | `project: mohist` (по умолчанию) / `banner` / `youer` |
| `arclight` | `version`, `project` | — | да | `project: forge` / `neoforge` / `fabric` |
| `file` | `path` | — | нет | `path: ./server.jar` |
| `direct`, `url` | `path` (URL) | — | нет | `path: https://example.org/server.jar` |

- `paper` + `project`: другой проект PaperMC (например, `folia`); по умолчанию `paper`.
- Quilt, Forge, NeoForge, Mohist, Arclight запускают установщик в папке сервера при первом старте (появятся `libraries/`, скрипты и т. п.) — это нормально.
- `direct` качается один раз и дальше берётся из кэша; чтобы перекачать — поменяй URL или удали кэш.

### `server-type`

Какие плагины считаются плагинами сервера:
- `paper` — принимаются и плагины с `plugin.yml`, и Paper-плагины, у которых есть только `paper-plugin.yml`;
- `spigot` — только `plugin.yml`; Paper-only плагин будет пропущен с сообщением в логе.

По умолчанию `paper` для `type: paper` и `spigot` для остальных. Если ядро `file`/`direct` — это Paper, укажи `server-type: paper`.

## `plugin-manager` и `mod-manager`

```yaml
plugin-manager:
  enabled: true
  ignore-failed: false
  cache-policy: check-first     # необязательно; действует на ВСЕ записи, и плагины, и моды
  gh-access-token: ''           # токен GitHub для type: github (лимит анонимных запросов — 60 в час)
  jenkins-access-token: ''      # 'user:token' для закрытых Jenkins

mod-manager:
  enabled: true
  ignore-failed: false
  gh-access-token: ''
  jenkins-access-token: ''
```

- Плагин-менеджер выключен на `fabric`, `quilt`, `forge`, `neoforge`, мод-менеджер — на `paper`, даже если `enabled: true`.
- `ignore-failed` касается записей, которые не удалось разобрать или развернуть (нет резолвера, нет обязательного поля, недоступный/неподписанный `remote-list`, ошибка индекса `kidou-api`). Если сам файл не скачался или не прошёл проверку — старт останавливается всегда.
- `mod-manager.cache-policy` читается, но не применяется: политику для модов задаёт `plugin-manager.cache-policy` или `cache-policy` записи.
- Токен у записи (`access-token`) важнее токена из менеджера.

## Настройки запуска

Задаются JVM-свойством (`-D...` перед `-jar`) или переменной окружения. Относительные пути считаются от корня запуска.

| Свойство | Переменная | По умолчанию |
|---|---|---|
| `dev.mikchan.mcnp.kidou.runtimeRoot` | `KIDOU_RUNTIME_ROOT` | текущая папка |
| `dev.mikchan.mcnp.kidou.cacheRoot` | `KIDOU_CACHE_ROOT` | `cache/kidou` |
| `dev.mikchan.mcnp.kidou.configFile` | `KIDOU_CONFIG_FILE` | `kidou-config.yml` |
| `dev.mikchan.mcnp.kidou.pluginListFile` | `KIDOU_PLUGIN_LIST_FILE` | `kidou-plugins.yml` |
| `dev.mikchan.mcnp.kidou.modListFile` | `KIDOU_MOD_LIST_FILE` | `kidou-mods.yml` |
| `dev.mikchan.mcnp.kidou.bukkitPluginFolder` | `KIDOU_BUKKIT_PLUGIN_FOLDER` | `plugins` |
| `dev.mikchan.mcnp.kidou.modFolder` | `KIDOU_MOD_FOLDER` | `mods` |
| `dev.mikchan.mcnp.kidou.staticPluginsFolder` | `KIDOU_STATIC_PLUGINS_FOLDER` | `static-plugins` |
| `dev.mikchan.mcnp.kidou.staticModsFolder` | `KIDOU_STATIC_MODS_FOLDER` | `static-mods` |
| `dev.mikchan.mcnp.kidou.networkConnectTimeoutMillis` | `KIDOU_NETWORK_CONNECT_TIMEOUT_MILLIS` | `10000` |
| `dev.mikchan.mcnp.kidou.networkReadTimeoutMillis` | `KIDOU_NETWORK_READ_TIMEOUT_MILLIS` | `60000` |
