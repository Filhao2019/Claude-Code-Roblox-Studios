# Working with the Roblox Studio MCP server

## Setup
1. In Studio: Assistant > `...` > Manage MCP Servers > **Enable Studio as MCP server**.
2. Use Quick connect for Claude Code, or run `python tools/setup_mcp.py`.
3. The server must be named `Roblox_Studio`: agent tool lists and permission rules use that name.

## Rules
- **Confirm the target.** `list_roblox_studios`, check the place name, pass its `studio_id`.
  MCP can reach any place you can open.
- **One writer.** Only one agent changes the place at a time. Readers may run in parallel.
- **Files win.** In `sync: rojo` projects, never `multi_edit` a script under a mapped folder;
  Rojo overwrites it. Edit the file.
- **Ask first:** inserting or uploading assets, saving the place, deleting instances you did not make,
  any data store write.
- Look up current APIs with `http_get` and the Studio skills instead of guessing.

## Verify loop (after any change a player can see)
1. `get_studio_state`; make sure sync has delivered your change (`script_grep` for a new line).
2. `start_stop_play` to start.
3. `get_console_output`; any error is a failure.
4. Do the thing as a player: `character_navigation`, `user_keyboard_input`, `user_mouse_input`.
5. `screen_capture`, then check the server-side result with `execute_luau` (read only).
6. Read the console again and stop play.

Report `PASS`, `FAIL` or `NOT TESTED` per acceptance criterion. Never report PASS for something not exercised.
