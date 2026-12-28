# Skyrim Gun Framework

**English** · [简体中文](README.zh-CN.md)

**SGF 0.16.5**　Developer preview · Windows x64 · Skyrim Special Edition 1.5.97 · SKSE64 2.0.20

Skyrim Gun Framework lets mod authors build firearms that share firing logic, ammunition management and save data. A pistol author can position both hands on the grip, animate the slide and choose exactly when an empty reload seats a new magazine. A rifle author can change the rate of fire, recoil pattern and support-hand placement while keeping the same controls, HUD and mastery progression.

**Installing Core alone gives you no weapons.** Players also need a compatible weapon pack. This repository contains runtime source, authoring tools and fictional examples. The private six-weapon test pack, third-party weapon assets and optional kill feedback media are excluded from this repository.

| Goal | Start here |
| --- | --- |
| Play with an existing weapon pack | [Installation](#install) · [Controls](#keys) |
| Make a first weapon | [Compile the example](#example) · [Connect it to Skyrim](#author) |
| Build or modify SGF | [Project layout](#structure) · [Build from source](#build) |
| Investigate or report a problem | [Troubleshooting](#qa) · [Contributing and licensing](#license) |

<a id="structure"></a>
## Project layout

| Component | Responsibility |
| --- | --- |
| [SGF-Core](SGF-Core/README.md) | `SGF.Core.dll` loads profiles and tracks firing, ammunition and action state. `SGF.Skyrim.dll` handles game input, character poses, hit detection, presentation and saves. The shared master is `SGF.esm`. |
| [SGF-SDK](SGF-SDK/README.md) | Profile compiler, binding and pose tools, validators, C++ headers, an offline simulator and examples. |
| Independent weapon packs | Each author supplies plugin records, meshes, textures, animation, audio and matching profiles. Multiple packs share one installation of Core. |

The project release number is 0.16.5. It uses native C ABI 4, the SGF4 weapon package format and `format` 1 authoring JSON. Check each version independently when upgrading an integration.

## Gameplay

- **Firing and reloading** — Semi-auto, full-auto and three-round bursts. Set the magazine commit time independently of the end of the animation. A partial reload, an empty reload and a cancelled reload can have different outcomes.
- **Aiming and recoil** — Tune hip fire and aiming down sights (ADS) separately. The player can walk while aiming. ADS blocks new sprint requests. Camera kick, weapon and arm movement, random spread and sustained-fire patterns have separate controls.
- **Animation** — Synchronize arms, fingers, magazines and moving parts during draw, inspection, reload and fire. A pistol can define both wrist transforms and 30 finger joints. The third-person pose raises the pistol for ADS and lowers it for sprinting. Available motion depends on the pack's tracks.
- **Hits and damage** — Choose hitscan, a projectile with travel time and drop, or legacy spell delivery. The newer damage model accounts for hit location, distance and target category. Default bullet headshots multiply damage by three on recognized ordinary targets and by four on dragons, giants and trolls. Jets and explosions have separate rules.
- **Feedback** — The lower-right HUD shows weapon name, loaded rounds, reserve and fire mode. Authors can configure the reticle, hit and kill feedback, muzzle effects and ejection. Casing impact sound is off by default. Weapons without a dedicated silhouette use a generic icon.

<a id="install"></a>
## Installation and upgrades

| Feature | Requirements |
| --- | --- |
| Runtime | Windows x64, Skyrim Special Edition **1.5.97** and **SKSE64 2.0.20**. The native plugins check the runtime version. AE 1.6.x and VR are currently unsupported. |
| Weapon packs using animation replacers | Install the compatible Open Animation Replacer (OAR), Address Library and animations specified by the weapon author. |
| Inventory classification | SkyUI and Inventory Injector provide the inventory integration. A missing category icon alone does not establish that a weapon failed to load. |
| Optional mastery carousel | Requires the separate `SGFMastery.esp` adapter and icons. The test setup used Custom Skill Menu 1.1.7, Custom Skills Framework 2.0.2, JContainers SE 4.1.13, SkyUI and ConsoleUtil SSE Extended. The F7 shortcut works without this adapter. |

1. Use a separate Mod Organizer 2 profile for testing. Back up both the `.ess` save and its matching `.skse` co-save. Close Skyrim and disable older copies of the runtime, scripts and test host.
2. Install a matching Core build or place the **contents** of `SGF-Core/build/Data` at the mod root. You should see `SGF.esm`, `SKSE`, `Scripts` and `Interface` directly at that level.
3. Install a compatible weapon pack. Load `SGF.esm` before plugins that depend on it. If a bundle already includes Core, keep only one active copy. A source archive cannot be installed as a playable mod.
4. Start Skyrim through SKSE. Obtain the weapon and its ammunition as described by the pack author. Equip it in the right hand, draw and check the HUD. Try firing, reloading and switching views.
5. Upgrade DLLs, the master, scripts, HUD and settings together. To roll back, restore the matching mod configuration and backed-up save pair.

<a id="keys"></a>
## Default controls

| Input | Action |
| --- | --- |
| Left mouse button | Fire using the current fire mode |
| Hold right mouse button | Aim on supported weapons, release to lower |
| `H` / `]` | Reload or finish chambering / inspect |
| `K` / `L` | Check the magazine / check the chamber |
| `N` / `Backspace` | Simulate or clear a jam / interrupt a cancellable action |
| `F7` | Open or close Firearm Mastery with a firearm drawn |
| Arrow keys / `Enter` | Select a node / spend a point |
| `Home` | In the equipped weapon's F7 panel, switch between ADS and a declared secondary skill |
| `Backspace` / `Delete` twice | Refund one eligible rank / reset all ranks in a test profile with free refunds enabled |

SGF exposes events for secondary skills and side-button melee. The weapon author implements the skill, bayonet or buttstock action. A gun with a secondary skill uses the right button for either ADS or that skill at a given time.

### Firearm Mastery

Firearm level is separate from character level. Normal progression starts at level 1 and grants one point every ten levels, up to ten points. Branch tiers unlock at levels 10, 20, 40 and 80. The first tier gains a second rank at level 30.

| Branch | Play style |
| --- | --- |
| Precision | Faster ADS and a stronger first shot after steadying aim |
| Firepower | Less horizontal drift, quicker burst recovery and sustained-fire bonuses |
| Tactics | Faster partial reloads, moving ADS and a quicker first aim after sprinting |
| Heavy Weapons | Faster draws, sustained jet damage, direct rocket hits and area effects |

Spend points across branches, then choose one level-80 specialization. At level 100, one specialization and one more point unlock **Rapid Frenzy** (极速狂热). Confirmed hits charge the ability. When active, it raises fire rate by 30% and stops eligible shots from consuming ammunition for six seconds, followed by an 18-second cooldown. Empty chambers and jams still require attention. Weapons with `SoulCasket=1` or `Fever=0` opt out.

Normal builds disable instant level 100 and free refunds. For a development profile, set `Development`, `Level100` and `FreeReset` to `1` in `SKSE/Plugins/SGF/Weapons/mastery.ini`. Debug and normal progress are stored separately. The optional carousel and F7 open the same tree. See the [progression and perk tables](SGF-Core/docs/0.16.md).

<a id="example"></a>
## Compile your first profile

Python 3.12 is enough for this example. Run the following PowerShell commands from the repository root. Each run uses a fresh temporary directory. `cove.lark` is a fictional 15-round semi-automatic pistol with placeholder record IDs.

```powershell
Push-Location .\SGF-SDK
$stage = Join-Path ([IO.Path]::GetTempPath()) ("sgf-" + [guid]::NewGuid().ToString("N"))
$packs = Join-Path $stage "packs"
New-Item -ItemType Directory -Path $stage | Out-Null
python -B tools/profiles.py examples --packs $packs
'{"id":"cove.lark","spell":2082,"grip":[0,0,0]}' | Set-Content "$stage/lark-host.json" -Encoding Ascii
python -B tools/host_binding.py "$packs/cove.lark.sgfp" "$stage/lark-host.json"
python -B tools/presentation.py motion-example/cove.lark.json --out "$packs/cove.lark.sgm"
Get-ChildItem "$packs/cove.lark.*"
Pop-Location
```

Expect `cove.lark.sgfp`, `cove.lark.sgh` and `cove.lark.sgm`. After building the SDK, open `SGF-SDK/build/SGF-Lab.html` and import the `.sgfp` to test firing, empty states and reload timing. Try changing `fire.capacity` to 17 in a copy of the example, compile again and verify the new capacity. The simulator does not load Skyrim meshes, animation or plugin records.

<a id="author"></a>
## Connect the weapon to Skyrim

1. Create a regular ESP with `SGF.esm` as a master. The current host binds the player's right hand. Put the WEAP, MISC ammunition and SPEL delivery records in the same regular ESP with an ASCII filename. ESL indexing, cross-plugin ammunition and automatic NPC handling are currently unsupported.
2. Give the weapon `SGF_WeapTypeFirearm` and either `SGF_FirearmOneHand` or `SGF_FirearmTwoHand`. Give the ammunition `SGF_FirearmAmmo`. The values 1001 and 1002 are SGF query identifiers. Keep them out of native Skyrim animation fields.
3. Choose a unique lowercase dotted ID of at most 47 ASCII bytes. Replace references such as `CoveLark.esp|000820` with actual records. The binding's `spell` field takes the local ID in decimal, so `0x822` becomes `2082`.
4. Place matching files directly in `Data/SKSE/Plugins/SGF/Weapons/`. Avoid per-weapon subfolders. Restart Skyrim after editing.

| Same-stem files | Purpose |
| --- | --- |
| `.sgfp` and `.sgh` | Gameplay profile and Skyrim binding. Both are needed in game |
| `.sgm` | Draw and part curves, recoil and sound markers |
| `.sga` | First- and third-person arm, finger and weapon tracks. Requires a matching `.sgm` |
| `.sgr` | Weapon class for sustained-fire behavior |
| `.ini` | Host input, aiming, movement, damage, effects and skill switches |

For a two-handed pistol stance, enable `PistolGrip=1` in `[Aim]` and supply `HipRear` plus the wrist and finger data in `[PistolGrip]`. Enable `ThirdPersonArmGrip=1` in `[Movement]` for third person. Check the sights, wrists and grip at both hip and ADS positions, then examine the transitions out of reload, inspection and sprint. External assets need compatible skeletons, coordinates and timing.

[Profiles](SGF-SDK/docs/author.md) · [Animation tracks](SGF-SDK/docs/presentation.md) · [Sights and grip](SGF-SDK/docs/aim.md) · [Ballistics](SGF-SDK/docs/ballistics.md) · [Damage](SGF-SDK/docs/damage.md) · [Effects](SGF-SDK/docs/effects.md) · [Melee events](SGF-Core/docs/melee-request.md)

<a id="build"></a>
## Build from source

Keep `SGF-Core` and `SGF-SDK` side by side. The test setup uses Windows x64, Python 3.12, Zig 0.13.0 and Node.js. Replace the example tool paths below. Point the Core build at a new or empty directory.

- For offline regression alone, run `tests/verify.py` as shown below. For the standalone simulator, run the SDK's `tools/build.py` without `--sdk`.
- The game build requires the full SKSE 2.0.20 source. The build scripts take `--sdk` pointing to the directory containing `skse64` and `skse64_common`. Place `PapyrusAssembler.exe` next to the Papyrus compiler. The includes directory must contain the game and SKSE script declarations and `TESV_Papyrus_Flags.flg`.
- Core copies the prebuilt HUD by default. Rebuilding the HUD additionally requires fonts, Pillow, Java and FFDec. See the [HUD build notes](SGF-Core/host/hud/README.md).

```powershell
$zig = "C:\Tools\zig\zig.exe"
$skse = "C:\Tools\skse64_2_00_20\src\skse64"
$compiler = "C:\Tools\Papyrus Compiler\PapyrusCompiler.exe"
$includes = "C:\Tools\Papyrus\ScriptIncludes"

Push-Location .\SGF-Core
python -B tests/verify.py --zig $zig
python -B tools/build_core.py --zig $zig --sdk $skse --compiler $compiler --include $includes --out build/Data
Pop-Location

Push-Location .\SGF-SDK
python -B tools/build.py --zig $zig --sdk $skse --out build
Pop-Location
```

The installable runtime is in `SGF-Core/build/Data`. The SDK build directory is for development and tests. Once you have a separate weapon pack, run this read-only check.

```powershell
python -B SGF-SDK/tools/check_firearm.py "MyWeapon/Data" --core "SGF-Core/build/Data" --skyrim
```

Exit code `0` means the supported checks passed, `1` indicates invalid data and `2` means the input exceeds the validator's coverage. The tool handles a subset of records and loose files. Test animation, sound, menu interaction and save behavior in game.

<a id="qa"></a>
## Troubleshooting and verification

| Symptom | First checks |
| --- | --- |
| Equipping does nothing | Check the runtime, both DLLs, the ESP, the weapon ID and its binding. Conflicting IDs or weapon references are skipped. The batch limit is 256 valid profiles. |
| Right click does not aim | Check whether ADS is enabled or a secondary skill selected. Verify bindings, `ExclusiveFire` and both sight anchors. |
| No ammunition panel | Check the winning copies of `Scripts/SGF_Player.pex`, `Interface/SGF/FirearmHUD.swf` and `SKSE/Plugins/SGF/FirearmHUD.ini`. |
| Identical guns share rounds | Independent state depends on a usable engine instance ID. Copies without one share anonymous profile state. See [instance persistence](SGF-Core/docs/instances.md). |
| Crash on exit | Record the exception offset, full stack and OAR version. Use the [earlier exit investigation](SGF-Core/docs/SGF-0x132BEF-OAR退出诊断.md) only for matching stacks. |

For a compatibility check, start unarmed. Draw, change views, walk while aiming and sprint to a complete stop. Reload, jump, inspect, equip and unequip through the inventory, save, reload and exit. In an issue, include versions, reproduction steps, expected and observed behavior, and logs stripped of personal information. For pose problems, identify the view, skeleton and animation replacers.

<a id="license"></a>
## Contributing and licensing

Minimal reproductions, compatibility reports, documentation fixes and original code are welcome. Check asset provenance before submitting. Include offline regression coverage for behavior changes where possible and describe what you verified in game. Keep game files, third-party mod archives, private weapons, recordings, saves and local paths out of submissions.

The repository's root `LICENSE` governs code permissions. If no license has been added, obtain permission before copying, modifying or redistributing the code. The three base feedback sounds have [separate asset terms](SGF-Core/assets/feedback/ASSET_LICENSES.md). Weapon assets supplied by authors retain their own terms.

**Roadmap** — Improve third-party weapon integration, cross-skeleton validation and automated tests. Trainer services, set draws and individual equipment skills are outside this build.
