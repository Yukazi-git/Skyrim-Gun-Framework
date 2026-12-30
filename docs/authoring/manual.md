# Build your first SGF weapon by hand

[简体中文](manual.zh-CN.md) · [AI-assisted workflow](ai.md) · [SGF home](../../README.md) · [Lesson files](aster/)

Build **Aster**, a fictional two-handed energy weapon. Your first checkpoint is a HUD reading `12 / 24` from a stack of 36 cells. Then check the trigger, inspection, reload and sights independently.

Use **SGF 0.18.0, Windows x64, Skyrim SE 1.5.97 and SKSE64 2.0.20**. You author the records, model and values. Two small Python scripts handle binary formatting and reference checks. No private SDK or DLL compilation is needed for the exercise.

> [!IMPORTANT]
> The [lesson folder](aster/) contains parameters and teaching scripts. Supply your own ESP, meshes, textures and audio. Custom arm animations are outside this lesson. To try configuration alone, work through steps 1 and 4 and skip the ESP check. Complete steps 2 and 3 before testing in Skyrim. Use a separate MO2 profile and a temporary character.

## 1. Generate four files

Install [SGF Core](https://github.com/Yukazi-git/Skyrim-Gun-Framework/releases/tag/v0.18.0) and enable `SGF.esm`. Leave optional Mastery disabled for the first test. Prepare Python 3.10 or newer, [xEdit in SSEEdit mode](https://tes5edit.github.io/docs/3-basicuse.html) and [NifSkope](https://github.com/niftools/nifskope/releases). You can also author records in the Creation Kit and review them in SSEEdit.

Download the [main branch ZIP](https://github.com/Yukazi-git/Skyrim-Gun-Framework/archive/refs/heads/main.zip). Extract and copy `docs/authoring/aster` to a writable workspace. The lesson lives on main and postdates the original v0.18.0 tag. Install the runtime from the separate release.

Open PowerShell beside [aster.json](aster/aster.json), [build.py](aster/build.py) and [check_esp.py](aster/check_esp.py). Substitute `python` for `py -3` if that is your Python command.

```powershell
py -3 --version
py -3 build.py aster.json build
py -3 build.py aster.json build --check
```

Use a **new** output directory for each build. The last command recomputes the files and compares them byte for byte without writing. Expect four `OK` lines under `build/SKSE/Plugins/SGF/Weapons/`.

| File | Bytes with unchanged inputs | Purpose |
| --- | ---: | --- |
| `workshop.aster.sgfp` | 237 | Profile ID, rate, capacity, timing, nodes and record references |
| `workshop.aster.sgh` | 336 | Host binding, fallback spell and two grip points |
| `workshop.aster.sgm` | 760 | Weapon node tracks and a single firing sound cue |
| `workshop.aster.ini` | 252 | Input, hitscan, damage and sight coordinates |

Edits can change the sizes. `--check` covers only these files. It cannot verify an ESP or prove Skyrim loaded them. **Renaming JSON to SGFP will fail.** The script reads JSON and writes the binary profile that SGF discovers.

## 2. Create the plugin

Launch SSEEdit through MO2 with `Skyrim.esm` and `SGF.esm` loaded. Create a regular `WorkshopAster.esp` with the ESL flag off and confirm both masters are present. Add new records to your plugin or use `Copy as new record into…` on suitable starting records. Give each a unique EditorID. Save only your plugin. An override retains the original record's identity, so use new records here.

**Keep the IDs assigned by your editor and update the JSON.** The table uses sample values. For a regular ESP, a displayed WEAP FormID of `05000810` gives local ID `000810`. Enter that six-digit hexadecimal string in `forms.WEAP`. Omit the load-order prefix, `0x` and the EditorID. Light plugins use different rules. Keep this lesson on a regular ESP.

| Record | Example local ID | Example EditorID | Editor settings |
| --- | --- | --- | --- |
| STAT | `000812` | `WA_AsterFirst` | Point `MODL` at the first-person NIF |
| WEAP | `000810` | `WA_Aster` | Name it Aster. Set `MODL` to the third-person NIF, `WNAM` to the STAT above and `ETYP` to [RightHand](https://papyrus.bellcube.dev/skyrimse/script/weapon/function/setequiptype/) |
| MISC | `000811` | `WA_AsterCell` | Name it Aster Cell. Give this stackable item a world model. The vanilla arrow record type AMMO will fail the SGF check |
| SPEL | `000814` | `WA_AsterShot` | A valid fallback spell in the same plugin. Use a harmless effect with no lingering side effects for the lesson. Keep damage on a single path |
| SNDR | `000816` | `WA_AsterReport` | Set a sound category and output model. Point the descriptor to your own short sample, such as `fx\WorkshopAster\Fire.wav` |
| SOUN | `000815` | `WA_AsterFire` | Set `SDSC` to the SNDR above. The motion track triggers this SOUN |
| ARTO | `000813` | `WA_AsterFlash` | Set `MODL` to a valid effect mesh. Registering a flash reference alone does not spawn particles |

**Add the existing keywords from SGF.esm** to KWDA. A new keyword with the same name in your ESP has a different identity.

| Object | Required SGF keywords | Local IDs in SGF.esm |
| --- | --- | --- |
| WEAP | `SGF_WeapTypeFirearm` and `SGF_FirearmTwoHand` | `000800` and `000801` |
| MISC | `SGF_FirearmAmmo` | `000803` |

The two-hand keyword classifies the grip. The item still goes in the right hand. Use a neutral Staff animation type as the carrier, set native weapon damage to zero and clear inherited enchantments, automatic casts, weapon scripts and duplicate attack sounds. Leave global player behavior alone. For a one-handed variant, replace the two-hand keyword with `SGF_FirearmOneHand` (`000802`). Both or neither will prevent attachment. The lesson checker specifically expects the two-handed version.

WEAP, MISC and SPEL must resolve in the same plugin. The host checks the spell even in hitscan mode. Link the STAT through `WNAM` in your ESP. Its ID in JSON is for verification. The HUD uses the WEAP display name, so updating `label` alone will leave the inventory name unchanged.

## 3. Prepare both views

Use Skyrim SE meshes you created or have permission to use. You can start with one simple model for both views. Keep the game's attachment root outside the animated nodes. Parent the pieces as shown.

```text
Weapon model root
└─ SGF_Rig
   ├─ Body             (fixed housing)
   ├─ SGF_Mag          (detachable magazine mesh)
   ├─ SGF_Bolt         (sliding part mesh)
   ├─ SGF_Muzzle       (emission point)
   └─ SGF_Sight        (rear sight reference)
```

- Inspect names and parent links in both NIFs. The magazine and slider geometry must belong to their respective nodes. Moving an empty node leaves geometry welded to the body in place.
- The lesson writes zero rest translation and identity rotation for `SGF_Rig`, `SGF_Mag` and `SGF_Bolt`. Give them unit scale. Put modeling offsets in children or the mesh itself. If your rig needs nonzero rest offsets, update the node data in the script too.
- Work in one local weapon space with +Y forward and +Z up. Measure `grip`, `support`, `rear` and `front` and enter each as three numbers. Separate the grip points. For sight alignment, give `front` a greater Y than `rear`. Moving a sight node in the model does not update the INI.
- The sample animates the body, magazine and slider only. You supply any custom `.sga` arm motion, custom idle, particle layers or weapon silhouette. The vanilla arm pose may still be visible. Verify mechanical movement before fitting the character's arms.

## 4. Match the records to the profile

Set the plugin filename and local IDs in JSON. Keep `workshop.aster` for the exercise. Pick a unique lowercase ID such as `myatelier.comet` for your own mod, with a distinct plugin name, EditorIDs and asset directory. The script accepts a dotted ID of up to 47 characters and a short ASCII ESP filename. Rebuild both binaries together to keep their ID, WEAP and MISC strings identical.

```powershell
py -3 build.py aster.json build02
py -3 build.py aster.json build02 --check
py -3 -B check_esp.py aster.json ".\WorkshopAster.esp"
```

Use your real plugin path in the last command. This read-only check covers the seven local records, masters, keywords, right-hand slot, model path fields, WNAM and SDSC. For files above 32 MiB, compressed target records, extended fields or light plugins, inspect manually in SSEEdit. Also run [Check for Errors](https://tes5edit.github.io/docs/7-mod-cleaning-and-error-checking.html) and inspect texture paths in the model. Neither script creates the ESP.

| Goal | Where to edit | Check |
| --- | --- | --- |
| Increase capacity to 16 | JSON `capacity` | First equip on a fresh character with 36 cells shows `16 / 20` |
| Adjust semi-auto cadence | JSON `rpm` | 300 gives a nominal 200 ms interval. Holding the button still fires once |
| Change base damage | JSON `damage` | Starts at 20. Hit region, armor and other modifiers affect actual health loss |
| Retiming reloads | `numbers` and the magazine track `end` in `build.py` | Partial reload inserts at 850 ms and ends at 1300 ms. Empty reload inserts at 950 ms, readies at 1450 ms and ends at 1700 ms. Align the track when changing these values |
| Adjust inspection | Action 1, `roll` in `build.py` | The track requests 16 degrees at the peak and zero at both ends. Grip constraints affect the result. Sight alignment also depends on skeletal reach |

`[Ballistics] Mode=1` selects hitscan. `[Damage] Mode=1` enables location-based damage. Keep these sections separate. Use decimal integers and place comments on their own lines. Invalid ballistics or a missing SGF damage spell can cause fallback to SPEL. With this lesson's harmless spell you may see ammo consumed without damage.

## 5. Install in an isolated profile

Place the **SKSE folder** from your latest build alongside your ESP and original assets. The archive root should look like this in MO2.

```text
WorkshopAster.esp
Meshes/WorkshopAster/Aster_1P.nif
Meshes/WorkshopAster/Aster_3P.nif
Meshes/WorkshopAster/Cell.nif
Meshes/WorkshopAster/Flash.nif
Textures/WorkshopAster/...
Sound/fx/WorkshopAster/Fire.wav
SKSE/Plugins/SGF/Weapons/workshop.aster.sgfp
SKSE/Plugins/SGF/Weapons/workshop.aster.sgh
SKSE/Plugins/SGF/Weapons/workshop.aster.sgm
SKSE/Plugins/SGF/Weapons/workshop.aster.ini
```

In the plugin, model paths start below `Meshes` and sound paths below `Sound`. Keep the outer `build02` directory and earlier builds out of the archive. In MO2's Data tab, confirm that all four files are directly under `SGF/Weapons` and the SGF DLLs come from Core 0.18.0. Load `SGF.esm` before `WorkshopAster.esp` and restart Skyrim through SKSE.

## 6. Verify one sequence

On a temporary character, open the console and run `help "Aster" 4`. Identify the WEAP and MISC rows. Run `player.additem <full-WEAP-ID> 1` and `player.additem <full-MISC-ID> 36`, replacing the entire bracketed placeholders with the current full IDs. The console uses full IDs while JSON uses local IDs. Close the console, equip in the right hand and draw.

| Action, in order | Expected with the original 12-round configuration |
| --- | --- |
| First equip with 36 cells | HUD shows `12 / 24` for magazine / reserve |
| Hold and release right mouse | Aim and return without consuming ammo. Inspect sight alignment |
| Hold left mouse for 0.6 seconds, then release | One semi-auto shot, `11 / 24`. Check the slider and sound |
| Press H and wait | `12 / 23`. Inventory total remains 35 |
| Press `]` (US keyboard, scan code 27) | Inspect and return to rest, still `12 / 23` |
| Fire individual shots until empty, then press H | `0 / 23` → `12 / 11`. Check the end of the empty reload |
| Holster, switch views and reload a temporary save | Check movement, camera, input and ammunition. Switch to a normal weapon and confirm SGF releases control |

The ammo, aiming and action states were checked offline using the released Core and a simulated host. Check your actual ESP, meshes, hands, sound, damage, menus and saves in Skyrim.

## 7. Troubleshoot by symptom

| Symptom | Check first |
| --- | --- |
| Item exists but no HUD | Right-hand equip, both WEAP keywords and the winning providers for the SGF scripts and HUD |
| `SGF \| Host unavailable` | SKSE version, both DLLs loading and older copies overriding them |
| `SGF \| Missing or invalid weapon binding` | Plugin name, three required types and IDs, SGH filename and internal ID. Duplicate IDs or two profiles claiming one WEAP can cause both to be skipped |
| No reserve | Count the correct MISC stack and check its reference. AMMO will fail |
| Motion or right mouse fails | Check SGM, three nodes, `ExclusiveFire=1`, `[Aim] Enabled=1` and sight positions. Default left mouse maps to Right Attack/Block, right mouse to Left Attack/Block |
| No gunshot or flash | Check SOUN → SNDR → WAV. Add flash playback separately. Hit and kill feedback are separate events |
| Old values persist | Check winning files in MO2 and saved magazine state. Profiles are discovered at startup. Restart for changes |

**Before sharing**, document where to get the weapon and ammo. Add recipes or a vendor in your own plugin if you want normal acquisition. Retest in a fresh MO2 profile with only your dependencies and mod. Exclude framework DLLs, SGF.esm, saves, work scripts and assets without redistribution rights. [Report a reproducible issue](https://github.com/Yukazi-git/Skyrim-Gun-Framework/issues/new?template=bug-report.md) if you get stuck.
