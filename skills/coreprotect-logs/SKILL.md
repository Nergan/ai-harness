---
name: coreprotect-logs
description: "Safely query live CoreProtect SQL databases (read-only) to inspect Minecraft block changes, containers, chat, commands, and player sessions. Use whenever given CoreProtect database credentials or asked to investigate CoreProtect logs."
---

# CoreProtect Database Investigation

Query live CoreProtect databases strictly read-only without stalling the production server or leaking credentials.

## 1. Safety & Credentials (Critical)

- **Read-only only:** Execute only `SELECT`, `SHOW`, `DESCRIBE`, or `EXPLAIN` statements. Never run `INSERT`, `UPDATE`, `DELETE`, `ALTER`, or `DROP`.
- **Keep credentials off disk:** Pass DB passwords via in-memory environment variables (e.g., `MYSQL_PWD`) or transient client bindings. Never write host/login/password into files in `tmp/`, scripts, or logs.
- **Protect the live database:** CoreProtect tables (`co_block`, `co_container`, `co_item`) often hold tens of millions of rows. Always include a tight `LIMIT` (e.g., `50`–`200`), and run `EXPLAIN` first on any non-trivial or broad query to confirm an index is used.

## 2. Indexes & Query Strategy (Avoid Full Table Scans)

Check table prefix first if non-standard (`SHOW TABLES` — default prefix is `co_`).

1. **Resolve IDs first:** Look up integer IDs in the small reference tables (`co_user`, `co_world`, `co_material_map`, `co_entity_map`, `co_blockdata_map`) *before* querying large tables. Never join large tables on string names or `LIKE` patterns.
2. **Respect composite index prefixes:**
   - `co_block`, `co_container`, and `co_item` have **no standalone `time` index** — they are indexed only by `(wid, x, z, time)`, `(user, time)`, and `(type, time)`.
   - **Never** query `co_block`/`co_container`/`co_item` with only `time >= ...` (or `wid` + `time` without `x` and `z`) — that triggers a full table scan. Always anchor on `user = <id>`, `type = <id>`, or `(wid = <id> AND x BETWEEN ... AND z BETWEEN ...)` together with `time >= <unix_sec>`.
   - `co_chat`, `co_command`, `co_session`, and `co_sign` *do* have a leading `(time)` index (in addition to `(user, time)` and `(wid, x, z, time)`).

## 3. CoreProtect Schema Quick Reference

- **`time`:** Unix epoch seconds (integer). Format with `FROM_UNIXTIME(time)` when presenting findings.
- **`co_block.action`:** `0` = break/remove, `1` = place, `2` = interaction.
- **`co_container.action`:** `0` = take/remove, `1` = put/deposit.
- **`co_session.action`:** `0` = logout, `1` = login.
- **`rolled_back`:** `0` = active, `1` = rolled back (display or filter explicitly).
- **Binary blobs (`meta` / `metadata` / `data`):** Serialized binary data, not plain text — do not dump raw bytes into chat; use `co_blockdata_map` for readable block state strings.