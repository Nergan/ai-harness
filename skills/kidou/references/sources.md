# Источники плагинов и модов — полный справочник

## Содержание
- Общие поля записи
- Как Kidou выбирает файл (`match`)
- `modrinth`, `spigot`, `github`, `jenkins`, `direct`, `file`
- `essentialsx`, `essentialsx-dev`, `geyser`, `luckperms`
- `remote-list`
- `kidou-api`

## Общие поля записи

| Поле | Что это |
|---|---|
| имя записи (ключ) | имя файла в `plugins/`/`mods/`; при совпадении имён работает первая запись |
| `type` | источник; по умолчанию `direct` |
| `enabled` | `false` — запись игнорируется |
| `cache-policy` | `check-first`, `download-first`, `download-only`, `cache-first`, `cache-only` (если не задана глобальная в `plugin-manager`) |
| `access-token` | токен к источнику для этой записи (`github`, `jenkins`, `kidou-api`) |
| `with-prerelease` | `true` — разрешить пре-релизы (`github`, `essentialsx`, `kidou-api`) |
| `match` | регулярка на имя файла (см. ниже) |

Каждый скачанный файл Kidou проверяет: для плагинов — что это плагин сервера (`plugin.yml`, или `paper-plugin.yml` на Paper), для модов — что это мод (`fabric.mod.json`, `quilt.mod.json`, `META-INF/mods.toml` или `META-INF/neoforge.mods.toml`). Не прошёл — старт останавливается.

## Как Kidou выбирает файл

Когда у версии/релиза несколько jar:
- есть `match` — первый jar, имя которого **целиком** совпадает с регуляркой (без учёта регистра);
- нет `match` — первый jar, в имени которого есть `paper`, потом `spigot`, потом `bukkit`; если таких нет — первый jar (у Modrinth — основной файл версии).

Регулярку пиши в одинарных кавычках YAML и экранируй `.` и `+`: `'lithium-fabric-0\.15\.4\+mc1\.21\.1\.jar'`. Чтобы закрепить только платформу, но не версию: `'.*-fabric-.*\.jar'`.

## `modrinth`

```yaml
CoreProtect:
  type: modrinth
  id: coreprotect          # slug из modrinth.com/plugin/<slug> или /mod/<slug>, либо ID проекта
```

- **Плагины:** Kidou берёт версии с загрузчиком `paper`, `spigot` или `bukkit`, без фильтра по версии игры.
- **Моды (Kidou ≥ 1.1.8):** версии под загрузчик сервера и `jar.version`:
  `fabric` → fabric; `quilt` → quilt, fabric; `forge` → forge; `neoforge` → neoforge; `mohist` → forge+neoforge до 1.20.1, дальше neoforge (`project: banner` → fabric, `youer` → neoforge); `arclight` → загрузчик из `jar.project`.
- Берётся самая новая подходящая версия, где есть файл под `match` — так `match` закрепляет конкретную версию.
- Генерация и проверка записей: `scripts/modrinth_entries.py` (см. SKILL.md).

## `spigot`

```yaml
ClearLagg:
  type: spigot
  id: 68271                # число из адреса spigotmc.org/resources/<имя>.<id>/
```

Только плагины; последняя версия ресурса через Spiget. Работает только для ресурсов, которые можно скачать напрямую (не внешняя ссылка и не премиум).

## `github`

```yaml
ViaVersion:
  type: github
  id: ViaVersion/ViaVersion   # owner/repo
  match: 'ViaVersion-.*\.jar'
  with-prerelease: false
```

Последний релиз (или пре-релиз при `with-prerelease: true`), файл из ассетов. Анонимно GitHub даёт 60 запросов в час на IP — для многих записей или частых рестартов задай `gh-access-token` в менеджере или `access-token` в записи; при исчерпании лимита Kidou берёт кэш.

## `jenkins`

```yaml
FAWE:
  type: jenkins
  url: https://ci.athion.net/job/FastAsyncWorldEdit/
  match: 'FastAsyncWorldEdit-Paper-.*\.jar'
  # id: "612"                # закрепить номер билда
```

Последний успешный билд или билд с номером `id`. Закрытый Jenkins — `jenkins-access-token: 'user:token'` в менеджере или `access-token` в записи.

## `direct`

```yaml
MyPlugin:
  type: direct
  url: https://example.org/files/myplugin.jar
  ttl: 1                   # необязательно, дней
```

- Без `ttl` файл качается **один раз** и дальше берётся из кэша (новая версия по той же ссылке не подтянется).
- `ttl: N` — перекачивать, если копия в кэше старше N дней; `ttl: 0` — перекачивать на каждом старте.
- Ссылка должна отдавать сам jar (не страницу).

## `file`

```yaml
LocalPlugin:
  type: file
  path: ./builds/local-plugin.jar     # абсолютный или от папки запуска
```

Файл должен существовать к старту. Для «просто положить jar» удобнее `static-plugins/`/`static-mods/` — там записи не нужны.

## `essentialsx`, `essentialsx-dev`

```yaml
EssentialsX:
  type: essentialsx          # релиз с GitHub
EssentialsXSpawn:
  type: essentialsx
  id: Spawn                  # модуль: Spawn, Chat, Protect, AntiBuild, GeoIP, XMPP, Discord…
```

`essentialsx-dev` — то же из dev-сборок (Jenkins EssentialsX). Каждый модуль — отдельная запись.

## `geyser`, `luckperms`

```yaml
Geyser:
  type: geyser               # id: geyser (по умолчанию) или floodgate
Floodgate:
  type: geyser
  id: floodgate
LuckPerms:
  type: luckperms
```

Последняя сборка для Spigot/Paper.

## `remote-list`

Список записей, который лежит по ссылке и подписан ключом Ed25519. Записи из него Kidou добавляет так, будто они написаны в локальном файле; вложенные `remote-list` разрешены, циклы пропускаются.

```yaml
Network:
  type: remote-list
  url: https://example.org/kidou/plugins.yml
  cert: "<публичный ключ Ed25519, сырые 32 байта в Base64>"
```

Файл по ссылке — обычный `kidou-plugins.yml`/`kidou-mods.yml`, первой строкой подпись:

```yaml
sign: <подпись Ed25519 в Base64 над всем текстом после первой строки>
Plugin1:
  type: modrinth
  id: ...
```

Без `cert` или с неверной подписью список отклоняется (`ignore-failed` решает, остановить старт или пропустить). Когда копируешь чужой сервер с `remote-list`, `cert` копируется как есть — это публичный ключ.

## `kidou-api`

Версионированный источник: сайт отдаёт подписанный индекс версий пакета, а каждая версия — это jar, zip с jar или вложенный список.

```yaml
MyPackage:
  type: kidou-api
  url: https://example.org/kidou     # база источника, только HTTPS
  id: my-package
  key: "<публичный ключ Ed25519 источника, 32 байта в Base64>"
  version: "1.2"                     # необязательно: "1.2" — новейшая 1.2.x; без него — новейшая
  access-token: "..."                # необязательно; уходит только на хост из url
  with-prerelease: false
```

- Kidou ≥ 1.1.0. Полная спецификация протокола (для тех, кто делает источник) лежит внутри jar: `kidou-api/v1.md`.
- Ключ источника обычно публикуется самим источником; у записи его надо указать явно — без верной подписи индекс не принимается.
- Индекс и файлы кэшируются; без сети используется последний проверенный индекс.
