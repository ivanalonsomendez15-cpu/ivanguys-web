# GRIDLOCK V21.0 — TACTICAL FRONTIERS

- Four bespoke map redesigns in the existing catalog: Arsenal 54×40, Terracota 52×42, Metropolis 58×44, Duna 56×40. 4,836 walkable tiles, manually placed control points, distinct roofs, cover and connected routes. Inspired by CS2 design concepts, original layouts, no Valve assets. 22 maps and 25 weapons retained.
- Static radar raster cache; map callouts and tactical Atlas, specific spawn points, graph-distance enemy spawns, individual surface impact particles, weapon detail, material tint and longer fog distance.
- Version-isolated P2P, monotonic remote-state sequence checking, no dedicated authoritative server.
- Chromium tests offline with simulated local storage: all 22 maps connected, 12 control points and eight team base coordinates free, four control-mode starts, movement 48 units, actual shot 80→54 HP and ammo 30→29, rejection of stale sequence 1 after sequence 2 and acceptance of 3, 390 px mobile Atlas no horizontal overflow. Node syntax check passed. WebGL context unavailable; no physical GPU or real multi-device testing. No comparative FPS claim. Prior server-backed systems retained but not retested end to end.
- Remaining objectives: remaining 18 map rebuilds, simultaneous floors in combat, full 3D engine, authoritative servers, advanced anticheat, and other roadmap items. This is not completion of the full historical backlog.
- SHA-256: 1092b6e1c398c1ebe7273b30b20de78dc203859ffdb90f3f54d52385ec5f8085.
