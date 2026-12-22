# Testing

| Layer | Tool | Covers |
|---|---|---|
| Static | StyLua, Selene, luau-lsp | format, lint, types |
| Pure logic | Lune (`lune run tests/run`) | config, math, validators, migrations |
| In engine | Jest Lua, in Studio or Open Cloud Luau Execution | anything touching Roblox APIs |
| Playtest | Studio MCP verify loop | what a player sees |

`/check` runs the first two. Add Jest Lua (`jsdotlua/jest`) when you have code worth testing in engine.
A check that did not run is reported as not run, never as passed.
