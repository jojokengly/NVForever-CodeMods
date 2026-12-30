# Jojo’s NVForever Code Mods

One community source for 31 optional mods. Pick individual downloads in the launcher. A copy of Fallout New Vegas and a compatible NVForever build are required.

## Add the catalog

Open **NVForever Launcher → Code Mods → Manage Sources → Add Source** and paste

```text
jojokengly/NVForever-CodeMods
```

Review the source, confirm it and open **Browse**. Select a mod, review the requested permissions, install it and enable it. Start with one mod in a disposable profile. Back up saves before trying mods that change the world, quests or inventory.

The launcher checks each release separately. After updating the engine, refresh the source and check **Browse** again. The **Incompatible** filter helps explain unavailable downloads. API numbers are minimum clues only. Builds with the same API can differ in supported features. These are experimental packages without a full gameplay test across engines.

[Official nightlies](https://github.com/LootJunkieAzza/NVForever-Nightly/releases/latest) · [Playground R4](https://github.com/jojokengly/NVForever/releases/tag/v0.6.0-codemods-playground-20261218) · [Individual downloads](https://github.com/jojokengly/NVForever-CodeMods/releases/latest)

## Pick a first experiment

Recent official nightlies (December 26, 2026 and newer) accept APIs through 0.4, including Luau 0.4 bindings (`nvf.*`). Try these individually. Follow each linked guide for controls. Paths in the original developer guides refer to the engine checkout.

| Mod | API | First thing to try |
| --- | --- | --- |
| [Motion Overhaul](https://github.com/jojokengly/nvforever-motion-overhaul/releases/tag/v0.1.0-iter13) | 0.4 | Walk, turn and sprint in third person. Iteration 13 includes its animation bank despite the older manifest wording. Install from only one source. |
| [Mojave A-Life Warfare](mods/mojave-alife-warfare) | 0.4 | Press F7 to inspect the tactical map. Test separately from Mojave Dispatch, which also uses F7. |
| [Forge Studio](mods/forge-studio) | 0.4 | Open a live editing workspace in a disposable save. |
| [Tactical Grapple](mods/tactical-grapple) | 0.3 | Hold G to cast, release to coast and use X to switch modes. |
| [Recon Drone](mods/recon-drone) | 0.3.1 | Face open space, press F6 and raise the Pip-Boy with Tab. |
| [Rain & Wetness](mods/dynamic-rain-wetness) | 0.3.1 | Go outside and open the weather panel with F10. |
| [Mojave Dispatch](mods/coop-tactical-ping-bounties) | 0.3 | Mark a target with Y or open the bounty board with F7. |
| [Dual Render Scope](classic/mods/dual-render-scope) | 0.3.1 | Aim a scoped weapon in first person. Requires camera and viewmodel extensions. |
| [Surface Weather Field Trip](mods/surface-weather-demo) | 0.3.1 | Enable the mod’s weather pass in Settings while outdoors. |
| [Live Layout](mods/live-layout) | 0.3.1 | Blank workspace for builds with live editing tools. |
| [Goodsprings — A Rat Problem](mods/goodsprings-rat-problem) | 0.4 | **Work in progress.** Cellar quest prototype with unfinished dialogue and placement. |

## Playground features

Use a build with the corresponding APIs, such as Playground R4 (or upstream PR #9703 for Bunker Rounds). Never change a manifest’s API to force installation.

| Mod | API | First thing to try |
| --- | --- | --- |
| [Bunker Rounds](mods/bunker-rounds) | 0.3.1 | Enter `Rounds_Start` in the console to start a survival run (requires engine APIs from upstream PR #9703 / Playground R4). |
| [Advanced Dual Render Scope](mods/dual-render-scope) | 0.5 | Aim through the weapon’s own lens. Leave the engine’s experimental 3D scopes off. |
| [SUPER ADVANCED OPTICS - MUST TRY](mods/super-advanced-optics) | 0.5 | Next-generation dual-render 3D PiP optics for every scoped weapon. Aim down sights and wait a second. |
| [Modular Equipment](mods/modular-equipment) | 0.6 | Draw a Service Rifle or 9mm Pistol and press K to open the workbench. |

The two scope rows share one mod ID. The launcher can offer the classic package to older builds. Keep just one active.

## Upstream examples

This collection adds 17 examples from [NVForever main at 73f31c7](https://github.com/LootJunkieAzza/NVForever/tree/73f31c7ddb4285e6f588fd205ddf7c9c38b7f49d/examples/codemods). The eighteenth, `hello`, is already in the [official source](https://github.com/LootJunkieAzza/NVForever-Codemods). All 17 passed the December 22 nightly’s package and game-file checks. Some are small developer demonstrations.

| Try | Examples |
| --- | --- |
| Movement and travel | [Grapple Swing](mods/grapple-swing), [Wasteland Buggy](mods/wasteland-buggy), [Wasteland Companion](mods/wasteland-companion) |
| Weather, sound and vision | [Dynamic Weather](mods/dynamic-weather), [Dynamic Acoustics Helmet](mods/dynamic-acoustics-helmet), [Depth Visor](mods/depth-visor) |
| Encounters | [Bounty](mods/bounty), [Bounty Camp](mods/bounty-camp), [Mojave A-Life Caravan](mods/mojave-alife-caravan) |
| Animation | [Cape](mods/cape), [Motion Lean](mods/motion-lean), [Motion Creatures](mods/motion-creatures), [Automaton Rig](mods/automaton-rig-showcase) |
| Menus and scripting | [Cyberware Loadout UI](mods/cyberware-loadout-ui), [Hello Script](mods/hello-script) |
| Cross-mod calls | Install [Mojave Economy Core](mods/mojave-economy-core) before [Mojave Shop Addon](mods/mojave-shop-addon). |

Try Motion Lean and Motion Overhaul separately. The two grapple demos and the weather demos also work best as individual experiments.

## Source and credits

This is an independent collection. Each mod retains its authors and license in `codemod.toml`. Automaton Rig Showcase and Cyberware Loadout UI use GPL-3.0-or-later. The other mod manifests specify MIT OR Apache-2.0. See [MIT](LICENSE-MIT) and [Apache-2.0](LICENSE-APACHE). The catalog scripts use the [NVForever repository license](LICENSE).

- [Showcase](https://github.com/jojokengly/NVForever/pull/3) at `99a0b225a` supplies the classic scope, drone, rain, grapple and dispatch. The catalog includes generated sound effects.
- [Warfare](https://github.com/jojokengly/NVForever/pull/4) at `824966b68` and [Goodsprings](https://github.com/jojokengly/NVForever/pull/2) at `3bb6ab0e9` supply the campaign and quest. The quest is labeled WIP here. Its meshes embed their textures. Loose PNGs are kept in [source-art](source-art) outside the download.
- [Playground R4](https://github.com/jojokengly/NVForever/tree/73454a280f8a928945bdb938c8507184f844eea4) supplies the remaining examples, including the advanced scope, and the original catalog generator. Credit to the NVForever contributors and example authors.
- [Motion Overhaul](https://github.com/jojokengly/nvforever-motion-overhaul/tree/v0.1.0-iter13) by HazelHS and contributors is mirrored byte for byte. See [motion credits](MOTION-CREDITS.md) for NVIDIA MotionBricks and Quaternius attribution.

## Rebuild

For the 17 upstream examples, the source is pinned to the main commit linked above. The five audio generators supply the WAVs. Build Bounty, Cape, Motion Lean and Motion Creatures **inside that upstream checkout** so their relative SDK and WIT paths resolve. From each example folder run `cargo build --locked --release --target wasm32-wasip2` and copy the corresponding output (underscores replace hyphens) to `mods/<id>/mod.wasm` here. The release carries these binaries. The Cape fixture is excluded.

Use Python 3.11+, the original Iteration 13 ZIP pinned in [motion-source.json](motion-source.json), and a compatible Playground fnvtool. Set NVFOREVER_DATA to the installed game’s Data directory for the game-file check. Use a new output directory. Save the [previous index](https://github.com/jojokengly/NVForever-CodeMods/releases/download/v1.0.0/codemods-index.json) as `v1.0.0-index.json`.

```sh
python scripts/build.py --tag v1.1.0 --timestamp 1797964620 --previous v1.0.0-index.json --motion motion-overhaul-0.1.0-iter13.zip --output dist --fnvtool /path/to/fnvtool
```

For future releases bump versions for changed packages, supply the last index with `--previous`, choose a new tag and timestamp, and retain historical release assets. Publish the complete output together. Report issues with the engine build, mod version, other active mods and steps to reproduce. Omit personal paths and saves.
