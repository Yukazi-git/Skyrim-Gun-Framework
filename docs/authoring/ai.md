# Build an SGF weapon with an AI assistant

[简体中文](ai.zh-CN.md) · [Manual walkthrough](manual.md) · [SGF home](../../README.md) · [Lesson files](aster/)

Build **Aster**, a fictional energy weapon, with an AI assistant. First verify a 12-round semi-auto profile. Then change only capacity, predict what should happen and use the results to catch unintended edits. Use a coding assistant with access to your local workspace, or paste text into a chat and run the commands yourself.

Use **SGF 0.18.0, Windows x64, Skyrim SE 1.5.97 and SKSE64 2.0.20**. Copy one prompt at a time. Review what actually happened before moving on.

## 1. Give the assistant a workspace it can inspect

Download the [main branch ZIP](https://github.com/Yukazi-git/Skyrim-Gun-Framework/archive/refs/heads/main.zip), extract it and copy `docs/authoring` to its own workspace. Run commands from the `aster` subdirectory. Install Core separately from the [release](https://github.com/Yukazi-git/Skyrim-Gun-Framework/releases/tag/v0.18.0). Use Python 3.10 or newer. You can do the configuration exercises in steps 2 and 4 before you have an ESP or meshes.

| Give the assistant | What it should establish |
| --- | --- |
| [Manual](manual.md), [input data](aster/aster.json), [builder](aster/build.py) and [record checker](aster/check_esp.py) | Which inputs this version supports |
| Your plugin filename, record types, local IDs and keywords | Which weapon and ammo SGF will bind |
| Node trees from both views, local coordinates and relative sound paths | Whether the rig, sight points and sound links agree |
| Screenshots, steps and measured values for one issue | One targeted change and a repeatable test |

Use material you have permission to share. For an online assistant, a text table and screenshots with personal paths removed are enough. Keep credentials, private source, mod lists with personal data, third-party paid assets and saves out of prompts.

**Prompt 1**

```text
Help me build an Aster weapon project for SGF 0.18.0.
Read ../manual.md, aster.json, build.py and check_esp.py first.
Separate findings into verified from files, requires measurement, and requires Skyrim.
List the seven ESP records and links. Cite a filename or field for each claim.
Treat example IDs as placeholders. Leave unknown values unresolved.
Start with a read-only review. Do not edit the game, MO2, original plugin, framework DLLs or saves.
If you cannot run tools, give me commands and mark them as unexecuted.
```

A useful answer distinguishes the runtime, your plugin and the four generated files. If the assistant suggests registering JSON directly or using a missing compiler, ask it to identify the corresponding loader or executable. The public exercise uses only the supplied teaching scripts.

## 2. Establish a baseline

**Prompt 2**

```text
Use Python 3.10+ and the standard library. From the aster directory, build the
unchanged aster.json into a new directory called baseline with build.py.
Run the same command with --check. Stop if baseline already exists.
Do not download packages or run unknown programs.
List each file, byte count, purpose and actual command output.
State what remains unverified. Do not claim to have created an ESP,
verified the visuals or launched Skyrim.
```

Run these in PowerShell yourself if needed. If the assistant already built the files successfully, rerun just the check. Substitute `python` for `py -3` if appropriate.

```powershell
py -3 build.py aster.json baseline
py -3 build.py aster.json baseline --check
```

Expect **237 / 336 / 760 / 252 bytes** for `.sgfp / .sgh / .sgm / .ini` respectively. Look for the four `workshop.aster` files in `baseline/SKSE/Plugins/SGF/Weapons/`. If this fails, check the Python version, directory and input data before opening the game.

## 3. Author the records and let the assistant audit the links

Follow [steps 2 and 3 of the manual](manual.md) to create a regular ESP and two NIFs. Start with a housing, a separate magazine and a slider. Leave custom hands and particles for later. Replace the placeholders below with values read from SSEEdit and NifSkope. A screenshot alone cannot reveal 3D coordinates.

```text
Plugin = <actual regular ESP filename>
Masters = <actual list>
WEAP = <six-digit local hex ID>, ETYP = <slot>, WNAM = <STAT>, KWDA = <keywords>
MISC = <local ID>, KWDA = <keywords>
STAT = <local ID>, MODL = <first-person mesh path>
SPEL = <fallback spell ID in the same plugin>
ARTO = <local ID>, MODL = <effect mesh path>
SOUN = <local ID>, SDSC = <SNDR>
SNDR = <local ID>, ANAM = <relative audio path>
1P node tree = <from the first-person NIF>
3P node tree = <from the third-person NIF>
grip / support / rear / front = <four XYZ points in the same local weapon space>
```

**Prompt 3**

```text
Compare my measured table with the manual and report conflicts and missing values.
If anything is unresolved, stop after the report. Otherwise create my_weapon.json
and leave aster.json unchanged. Use only supported fields. Keep the scripts intact.
Check the two SGF keywords on WEAP, MISC ammo, SPEL, the direction of SOUN to SNDR,
the STAT linked by WNAM, and SGF_Rig, SGF_Mag and SGF_Bolt in both views.
Check that the records belong to the plugin and that references use local IDs.
List assets you cannot inspect.
```

Review `id`, `plugin`, `forms` and the four vectors yourself. Choose a unique ID for your own mod. If you keep `workshop.aster` for practice, enable only one build at a time. Substitute the actual ESP path below.

```powershell
py -3 build.py my_weapon.json my_build
py -3 build.py my_weapon.json my_build --check
py -3 -B check_esp.py my_weapon.json ".\WorkshopAster.esp"
```

The checker handles a limited set of regular ESP records for this two-hand exercise. Create any missing records. Use SSEEdit to review compressed or unsupported layouts. Even after a pass, check that the textures and audio load and that the sights line up.

## 4. Change one variable and catch unintended edits

Return to the original `aster.json` and `baseline` for this experiment. Leave your custom project untouched.

**Prompt 4**

```text
Copy aster.json to aster16.json and change only capacity from 12 to 16.
Before building, predict which files should change, the HUD at first equip with
36 cells, and the HUD after one shot followed by a reload.
Keep rpm, damage, coordinates, IDs and animation unchanged.
Build to build16 and run --check. Show the JSON diff, then compare SHA-256
for matching files. Stop and explain any unexpected changes.
```

To verify independently, copy the original file and edit that one value if `aster16.json` does not exist yet. Skip the build command if the output already exists.

```powershell
py -3 build.py aster16.json build16
py -3 build.py aster16.json build16 --check
Get-FileHash -Algorithm SHA256 -Path '.\baseline\SKSE\Plugins\SGF\Weapons\*','.\build16\SKSE\Plugins\SGF\Weapons\*' | Format-List Path,Hash
```

**Expected result**　Only the `.sgfp` hash changes. The file sizes can stay identical. The `.sgh`, `.sgm` and `.ini` files should match byte for byte. For each version, start with a fresh character and 36 cells. Enable one version at a time.

| Action | 12-round baseline | 16-round variant |
| --- | --- | --- |
| First equip | `12 / 24` | `16 / 20` |
| Hold left mouse for 0.6 seconds and release | `11 / 24` | `15 / 20` |
| Press H and wait | `12 / 23` | `16 / 19` |
| Press `]` and finish inspection | `12 / 23` | `16 / 19` |
| Fire until empty and press H | `12 / 11` | `16 / 3` |

These values were checked offline with the released Core and a simulated host. An existing instance can retain a saved magazine count. Use a fresh instance to evaluate capacity.

## 5. Diagnose one failure at a time

Package and test in a separate profile using [steps 5 and 6 of the manual](manual.md). Check the winning files in MO2 first. Adapt this example to your observed failure.

```text
The HUD works. Firing changes 12/24 to 11/24 and the slider moves, but the shot is silent.
Evidence I have: <SOUN, SDSC, SNDR, ANAM, WAV and the winning files in MO2>.
Rank three checks by likelihood. For each, give evidence, a way to rule it out
and the smallest fix. Start with the motion cue, SOUN, SNDR and audio file.
Recommend one change at a time and include a rollback. Treat inaccessible files as unverified.
```

If replacing audio changes cadence or damage, compare against the last build. For `Missing or invalid weapon binding`, start with the profile and plugin records. For an unresponsive right button, check the SGM, INI and input mapping. Restart the game after each change.

## 6. Make the final decision yourself

Ask the assistant for a file list, dependencies, acquisition instructions and a test table separating observed results, predictions and untested items. You verify permissions, first- and third-person animation, actual damage, audio, menu exit, holstering and reloading a save. Ship only your ESP, original assets and four matching files. Exclude framework DLLs, the lesson directory, backups, personal paths and test saves.
