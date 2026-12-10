# GRIDLOCK V23.0 — LOCAL MAP IMPORT

- V22 complete, with local Dust II explorer. Public HTML does not contain Valve map geometry, textures, collision data or the ZIP.
- Select the previously unpacked local ZIP folder (47 data blocks plus collision file), or original glTF/BIN exports. Data chunks parsed as text, not executed; bundled length and SHA-256 verified where Web Crypto is available.
- Approximate walking collisions require the local collision file; plain glTF/BIN uses free flight. Missing texture files use approximate material colors. Exploration only, not combat or multiplayer on the imported map.
- Tests: Node syntax; local Chromium with mocked storage and external scripts disabled, accepted original files, rejected missing BIN, recognized unpacked 47-block folder, closed viewer; no JavaScript errors observed in these tests. Full model rendering and physical GPU not verified in this release. Network protocol V22 retained because main game unchanged.
- SHA-256: c0d9b634af77095a86963e312e2616539b131ea922455b0229ce1eb9781bb415.
