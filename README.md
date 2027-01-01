![Skyrim Gun Framework](assets/sgf-banner.png)

**English** · [简体中文](README.zh-CN.md)　|　[Release notes](https://github.com/Yukazi-git/Skyrim-Gun-Framework/releases/tag/v0.18.1) · [Report a bug](https://github.com/Yukazi-git/Skyrim-Gun-Framework/issues/new?template=bug-report.md) · [Suggest a weapon feature](https://github.com/Yukazi-git/Skyrim-Gun-Framework/issues/new?template=weapon-feedback.md)

# Skyrim Gun Framework

SGF handles firing, reloads, ammunition and the combat HUD for **Skyrim Special Edition**. Each weapon pack can define how its guns move, shoot and sound. Players can switch between packs while keeping the same controls and optional Firearm Mastery progression.

## Download 0.18.1

Fixes a callback lookup failure that could crash weapon swaps with One Click Power Attack NG (OCPA). Only `SGF.Skyrim.dll` changed at runtime. The core DLL, weapon profiles, save format and optional Firearm Mastery 0.18.0 are unchanged.

**Windows x64 · Skyrim SE 1.5.97 · SKSE64 2.0.20**

This build requires these exact runtime versions. AE 1.6.x and VR are unsupported.

| MO2 installer | What you get |
| --- | --- |
| [**SGF Core** · 2.47 MiB](https://github.com/Yukazi-git/Skyrim-Gun-Framework/releases/download/v0.18.1/SGF-v0.18.1-FOMOD.zip) | Required for SGF weapons. Includes the runtime, HUD, three medal styles and hit sounds. |
| [**Firearm Mastery** · 3.18 MiB](https://github.com/Yukazi-git/Skyrim-Gun-Framework/releases/download/v0.18.1/SGF-Mastery-v0.18.0-FOMOD.zip) | Optional. Adds XP, four skill branches and the F7 panel. Skill labels are in Chinese. |

> [!IMPORTANT]
> **Bring a compatible weapon pack.** Neither installer adds a gun or ammunition. Installing Core alone leaves your inventory unchanged. Use the two FOMOD downloads above. GitHub’s *Source code* archives contain the repository files.

[All release files](https://github.com/Yukazi-git/Skyrim-Gun-Framework/releases/tag/v0.18.1) · [SHA-256 checksums](https://github.com/Yukazi-git/Skyrim-Gun-Framework/releases/download/v0.18.1/SHA256SUMS.txt) · [Installation and upgrade guide](docs/RELEASE-v0.18.1.md#english)

## Make your first SGF weapon

Build **Aster**, a semi-automatic energy weapon, with the [lesson files](docs/authoring/aster/). Both guides use the same example. You can test the configuration with Python 3.10+ before creating your own ESP, meshes and sounds.

| Workflow | English | 简体中文 |
| --- | --- | --- |
| Author the records and model by hand | [Manual walkthrough](docs/authoring/manual.md) | [手工制作教程](docs/authoring/manual.zh-CN.md) |
| Use an AI assistant and verify its changes | [AI-assisted walkthrough](docs/authoring/ai.md) | [AI 辅助教程](docs/authoring/ai.zh-CN.md) |

## Install with Mod Organizer 2

1. Install SKSE64 2.0.20 with its matching scripts. Launch the game through SKSE.
2. Install the Core ZIP, choose a medal style and enable `SGF.esm`.
3. Install a compatible weapon pack and its requirements. For inventory icons and categories, add SkyUI and Inventory Injector.
4. Optionally install the Mastery ZIP as a separate mod. The default F7 option needs no additional skill menu.
5. Check `SKSE/Plugins/SGF.Core.dll` and `SKSE/Plugins/SGF.Skyrim.dll` in MO2’s **Data** tab. By default, both should come from the 0.18.1 package. If a weapon pack requires a custom host, update it to a build with this fix and let that host override SGF.Skyrim.dll. An older host will undo the fix.

**Upgrading**　Back up your MO2 profile and matching `.ess` and `.skse` files first. Install into a clean mod directory and test on a copied profile. Check for missing plugins before saving. Legacy `Weapons/mastery.ini` files no longer enable Mastery.

## In play

| System | Behavior |
| --- | --- |
| Ammunition | SGF tracks ammunition per weapon. Interrupt a reload before the new magazine seats and the old count remains. Interrupt it after that point and the new rounds count. |
| Firing | Semi-auto, burst and automatic fire. Weapon authors can choose hitscan or projectile travel, spread and recoil. |
| Sights | Roll the mouse wheel while aiming through a compatible scope to select 2×, 4×, 6× or 8×. Only the lens area magnifies. Image detail depends on the resolution of the rendered frame. |
| Controls | On weapons with a secondary skill and sights, press an unbound **Home** key while drawn and idle to switch modes. With Mastery installed, use **Home** inside the **F7** panel. |
| Animation | Weapon packs supply first- and third-person poses and timing for drawing, reloading, inspecting and moving parts. |

### Choose your hit feedback

![Three kill medal styles showing the same streak counts](assets/sgf-medals.png)

From left to right, **Rank Chevrons**, **Orbital Dial** and **Crystal Shield**. Each uses the same ten-second streak window. Edit `SKSE/Plugins/SGF/FirearmHUD.ini` to adjust the reticle, hit markers and HUD.

### Firearm Mastery

Draw a compatible weapon and press **F7**. Use the arrow keys to select a talent and **Enter** to learn it. Gain a point every ten levels across Precision, Firepower, Tactics and Heavy Weapons.

The first level takes **12 XP**. At default settings, confirmed damage to a hostile target grants one hit XP per second at most, up to eight credited hits per enemy per engagement. A kill adds two XP. A shot followed immediately by a lethal secondary effect earns three XP in total. Damage must be confirmed through SGF. Tune the rewards and limits in `SKSE/Plugins/SGF/Mastery/mastery.ini`.

<details>
<summary>Optional star and gear entries for Custom Skill Menu</summary>

These entries require Custom Skill Menu, Custom Skills Framework, JContainers SE, SkyUI and ConsoleUtil SSE Extended. Enable `metaSkillMenu.esp` and `SGFMastery.esp`, with `SGF.esm` before `SGFMastery.esp`. Both entries share the same progress as F7.

</details>

## Support and development

This release passed offline checks. In-game results with specific mod lists, graphics settings and existing saves still need confirmation. [Report a problem](https://github.com/Yukazi-git/Skyrim-Gun-Framework/issues/new?template=bug-report.md) with your versions and steps to reproduce it. Please redact personal information from logs.

Weapon authors can [propose a behavior](https://github.com/Yukazi-git/Skyrim-Gun-Framework/issues/new?template=weapon-feedback.md) in English or Chinese. For a shell-by-shell shotgun, for example, describe what should happen if the player fires just after loading the second shell.

This release distributes the runtime and optional add-on. Core source, the authoring SDK and test weapons remain private. See the repository [license](LICENSE). The three feedback sounds have their own credits in `Sound/FX/SGF/Feedback/ASSET_LICENSES.md`. Independent weapon assets retain their own terms.
