# SGF 0.18.1 · Skyrim Gun Framework

SGF 为《上古卷轴 V：天际 特别版》提供枪械运行环境。武器作者可以接入开火、弹药、装填、检视、弹道、受击反馈、瞄具、部件动画和特效。主包没有武器或弹药可领取，请另装兼容武器包。

## 0.18.1 切枪兼容修复

修复了同时使用 One Click Power Attack NG（OCPA）时，切枪可能因找不到攻击回调而闪退的问题。本次只更换一个运行文件 `SGF.Skyrim.dll`。核心 DLL、武器配置、存档格式及可选的枪械精通 0.18.0 均保持原样。

SGF 保留游戏攻击处理器的原表地址，继续转交其他输入。若遇到同类问题，请附上触发按键及 MO2 中实际提供宿主 DLL 的模组名称。OCPA 并非安装前置。

## 下载与安装

| 文件 | 用途 |
| --- | --- |
| SGF-v0.18.1-FOMOD.zip | 必装。包含运行库、SGF.esm、HUD、命中音与三种击杀徽章 |
| SGF-Mastery-v0.18.0-FOMOD.zip | 可选。启用枪械精通、经验成长和技能面板，可选轮播入口 |
| badges.png | 从左至右为折翼军衔、星轨金章和翡翠晶盾 |
| SHA256SUMS.txt | 下载校验值 |

1. 适用 Windows x64、Skyrim SE 1.5.97 及 SKSE64 2.0.20。请完整安装 SKSE 的配套脚本，通过 SKSE 启动。其他游戏运行时不在本版支持范围内。
2. 用 MO2 分别安装各压缩包。主包三选一，启用 SGF.esm。击杀反馈默认开启，连杀窗口 10 秒。HUD 配置在 `SKSE/Plugins/SGF/FirearmHUD.ini`。
3. 需要成长系统时，再将枪械精通作为独立模组安装。默认只用 F7。另可选两种轮播图标，需要 Custom Skill Menu、Custom Skills Framework、JContainers SE、SkyUI 和 ConsoleUtil SSE Extended。启用 metaSkillMenu.esp 和 SGFMastery.esp，SGF.esm 排在 SGFMastery.esp 之前。详见 `Docs/SGF/Mastery/安装与使用.md`。
4. 安装兼容武器和它要求的前置。需要物品栏枪械分类和图标时安装 SkyUI 与 Inventory Injector。独立武器可能另需 OAR 等动画组件。
5. 在 MO2 的**数据**页检查 `SKSE/Plugins/SGF.Core.dll` 和 `SKSE/Plugins/SGF.Skyrim.dll`。默认让 0.18.1 主包提供这两个文件。如果武器包需要定制的 `SGF.Skyrim.dll`，请使用已集成此次修复的版本，并让它覆盖主包。保留旧的定制版会让修复失效。

## 操作与变化

- 支持瞄准镜的配置可用滚轮在 2、4、6、8 倍间切换，镜外画面保持原视野。镜内放大取自已渲染画面，远景细节受实际分辨率限制。仅在有效的开镜状态接管滚轮。
- 支持右键技能和机瞄的枪，未安装精通时可在拔枪完成、未瞄准的空闲状态按未被占用的 Home 切换。安装精通后从 F7 面板按 Home 切换。普通键位由武器包决定。
- 精通从 1 级正常成长，保留有效的正式进度。命中敌人并实际扣血才可能获得命中经验。默认每秒最多 1 点，同一敌人一次战斗最多 8 次，首次确认击杀另加 2 点。1 级升至 2 级需 12 点，10 级获得第一点天赋。独立扩展在 `SKSE/Plugins/SGF/Mastery/mastery.ini` 配置成长和入口。计算、存档与面板渲染仍由宿主和公共 HUD 提供。
- 经 SGF 确认的附加伤害与枪械直击共用命中间隔、单目标上限和首次击杀奖励。同一秒内主弹命中、附加效果补刀，默认合计 3 点。附加伤害不额外积攒极速狂热。未接入 SGF 的独立法术和近战攻击不会自动计入。
- 修复界面队列暂不可用时的镜层清理问题。退出瞄准、切换武器和打开菜单时让出视野及输入。去除开发用的跳跃和冲刺追踪。

## 升级与反馈

先退出游戏，备份 MO2 配置及同名的 .ess 和 .skse。保留旧环境以便回退，在副本里启用新版。用独立目录替换旧框架，避免合并安装后留下旧武器配置、HUD 和调试文件。旧版 Weapons/mastery.ini 不会开启精通。若存档依赖旧插件，请先检查缺失主文件提示，避免在缺少原武器或其他依赖的情况下覆盖原档。

本次构建经过离线自动化检查。新版安装器、游戏内输入、实际画面、第三方模组共存与长期存读档仍需在目标环境确认。反馈请附运行时版本、武器包版本、安装选项、重现步骤和脱敏日志。音效来源见 `Sound/FX/SGF/Feedback/ASSET_LICENSES.md`。

---

## English

SGF provides a firearm runtime for Skyrim Special Edition. It handles ammunition, firing, reloading, inspection, hit detection, feedback, optics, moving parts and effects. **Install a compatible weapon pack separately.** The framework adds no playable weapons or ammo.

### Weapon switching in 0.18.1

Fixes a callback lookup failure that could crash weapon swaps with One Click Power Attack NG (OCPA). Only `SGF.Skyrim.dll` changed at runtime. The core DLL, weapon profiles, save format and optional Firearm Mastery 0.18.0 are unchanged.

SGF preserves the original attack handler table and forwards unrelated input. For similar crashes, please report the key sequence and the mod supplying the active host DLL in MO2. OCPA is optional.

### Installation

1. Use Windows x64, Skyrim SE 1.5.97 and SKSE64 2.0.20 with matching scripts. Launch via SKSE. Other runtimes are unsupported.
2. Install **SGF-v0.18.1-FOMOD.zip** with MO2. Enable SGF.esm and select one of three medal styles. The preview shows Rank Chevrons, Orbital Dial and Crystal Shield from left to right. Edit `SKSE/Plugins/SGF/FirearmHUD.ini` for HUD settings. The default streak window is ten seconds.
3. Optionally install **SGF-Mastery-v0.18.0-FOMOD.zip** as a separate mod. The default F7 panel needs no additional menu. The star and gear menu entries require Custom Skill Menu, Custom Skills Framework, JContainers SE, SkyUI and ConsoleUtil SSE Extended. Enable metaSkillMenu.esp and SGFMastery.esp. Load SGF.esm before SGFMastery.esp. Skill labels are in Chinese.
4. Install a compatible weapon pack and its dependencies. SkyUI and Inventory Injector support the optional inventory labels and icons. Check `SKSE/Plugins/SGF.Core.dll` and `SKSE/Plugins/SGF.Skyrim.dll` in MO2’s **Data** tab. By default, both should come from the 0.18.1 package. If a weapon pack requires a custom host, update it to a build with this fix and let that host override SGF.Skyrim.dll. An older host will undo the fix.

### Controls and progression

- On supported scopes, use the wheel while aiming to select 2×, 4×, 6× or 8×. Magnification samples the rendered frame inside the lens. Detail depends on source resolution. The surrounding view keeps its original field of view.
- On dual-mode weapons, press an unbound Home key while drawn and idle to switch between sights and a secondary skill. With Mastery installed, press Home in the F7 panel.
- Mastery starts at level 1 or resumes normal saved progress. At default settings, confirmed damage to a hostile target awards up to one hit XP per second, with eight credited hits per target per engagement. A confirmed kill grants two extra XP. Level 2 requires 12 XP. Earn the first talent point at level 10. Configure progression in `SKSE/Plugins/SGF/Mastery/mastery.ini`. The shared host and HUD handle calculations, saves and rendering.
- Supplemental damage confirmed through SGF shares the hit timer, per-target cap and first kill award with direct hits. A main round followed immediately by a lethal effect grants three XP at default settings. This extra damage does not charge Fever. Unregistered spells and melee attacks do not automatically contribute.
- This build fixes deferred scope cleanup when the interface queue is unavailable and removes movement diagnostics.

### Upgrading and reporting issues

Back up the MO2 profile and matching .ess and .skse saves. Use a copied profile and replace the old installation in a clean mod directory. Keep the original setup for rollback. Check save dependencies before removing old weapon plugins. Legacy Weapons/mastery.ini files cannot enable Mastery.

This build passed offline checks. In-game integration, input, visual results, third-party compatibility and long play sessions still need validation on the target setup. Include the runtime, weapon pack, installer choices, reproduction steps and redacted logs in bug reports. See `Sound/FX/SGF/Feedback/ASSET_LICENSES.md` for the included sound credits.
