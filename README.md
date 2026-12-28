![SGF · Skyrim Gun Framework](assets/sgf-banner.png)

**English** · [简体中文](README.zh-CN.md)　|　[Releases](https://github.com/Yukazi-git/Skyrim-Gun-Framework/releases) · [Feedback](https://github.com/Yukazi-git/Skyrim-Gun-Framework/issues)

> [!IMPORTANT]
> **SGF is in testing. No public build or release date is available yet.**
>
> This repository currently describes the project. The Core source code, installable files, authoring tools (SDK) and test weapons are still private. GitHub’s `Download ZIP` gives you the repository files, which you can’t install as a mod with MO2.

# Skyrim Gun Framework

**SGF** gives weapon authors a shared system for firing, ammunition and saves in Skyrim Special Edition. Switch from one author’s pistol to another’s rifle and you keep the same controls, ammo display and Firearm Mastery progress. Each weapon can still feel different.

**Does Core give me any guns?** No. SGF Core handles the shared mechanics. A compatible weapon pack supplies the guns. Weapons shown in demos are for testing. Check the release notes when a build is published to see what it includes.

## What happens if I interrupt a reload?

Take an empty pistol. The author can set the ammo counter to update the instant the new magazine clicks into place. **Interrupt the reload before that click and the pistol is still empty.** Interrupt it just after and the new rounds already count, even if the animation hasn’t finished.

Another author can move that moment to match a different animation and sound cue. SGF tracks the ammunition and updates the HUD for both weapons.

## Features in testing

| System | In game |
| --- | --- |
| Firing and ballistics | Semi-auto, full-auto and three-round burst. Shots can hit instantly or travel over time with bullet drop. |
| Aiming and recoil | Hip fire and aiming down sights have separate spread and recoil settings. Weapons can follow different recoil patterns during sustained fire. |
| Animation | First- and third-person grips, aiming, reloads and inspections. The weapon pack supplies the motion for fingers, magazines and moving parts. |
| Combat HUD | Weapon name, rounds loaded, reserve ammo and fire mode, plus reticle and hit feedback. |
| Firearm Mastery | Progress independently of character level across four branches — Precision, Firepower, Tactics and Heavy Weapons. |

**Current test setup**　Windows x64 · Skyrim SE 1.5.97 · SKSE64 2.0.20. The test build does not support AE 1.6.x or VR. Features, interfaces and compatibility may change.

**Next priorities**　Make it easier to integrate independent weapon packs, check grips across different character skeletons and expand automated tests.

## Want to make a weapon pack?

Start with models, textures, animations and sounds you have permission to use. Mark the key moments in each reload and chambering animation. Packs are designed to share one copy of Core while authors set their own grips, fire rates, recoil and timing. Until the SDK is public, focus on assets and behavior. Configuration details may change.

Describe your use case in [Issues](https://github.com/Yukazi-git/Skyrim-Gun-Framework/issues) in English or Chinese. Include the weapon type, camera view, sequence of actions and expected result. A description is enough. Please keep private builds and third-party asset packs out of uploads.

> **Example request**　I’m making a shotgun that loads one shell at a time. In first person, if I press fire just after loading the second shell, I want the reload to stop, one shell to fire and one to stay loaded.

## How do I follow the release?

Choose **Watch → Custom → Releases** at the top of this repository to receive release notifications, or check [Releases](https://github.com/Yukazi-git/Skyrim-Gun-Framework/releases) directly.

SGF is intended to be open source. The Core source code is still private. This repository uses the [MIT License](https://github.com/Yukazi-git/Skyrim-Gun-Framework/blob/main/LICENSE). Models, animations, sounds and other assets in independent weapon packs have their own terms.
