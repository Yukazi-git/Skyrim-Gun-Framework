![天际枪械框架](assets/sgf-banner.png)

[English](README.md) · **简体中文**　｜　[发行说明](https://github.com/Yukazi-git/Skyrim-Gun-Framework/releases/tag/v0.18.1) · [反馈问题](https://github.com/Yukazi-git/Skyrim-Gun-Framework/issues/new?template=bug-report.md) · [建议武器功能](https://github.com/Yukazi-git/Skyrim-Gun-Framework/issues/new?template=weapon-feedback.md)

# 天际枪械框架

**Skyrim Gun Framework（SGF）** 为《上古卷轴 V：天际》特别版提供射击、换弹、弹药记录和战斗界面。不同作者可以为武器设计各自的动作、射击手感和声音。玩家切换武器包时，可以沿用熟悉的操作和枪械精通进度。

## 下载 0.18.1 正式版

修复了同时使用 One Click Power Attack NG（OCPA）时，切枪可能因找不到攻击回调而闪退的问题。本次只更换一个运行文件 `SGF.Skyrim.dll`。核心 DLL、武器配置、存档格式及可选的枪械精通 0.18.0 均保持原样。

**Windows x64 · Skyrim SE 1.5.97 · SKSE64 2.0.20**

本版仅支持以上游戏和 SKSE 版本，不支持 AE 1.6.x 或 VR。

| MO2 安装包 | 包含内容 |
| --- | --- |
| [**SGF 主包** · 2.47 MiB](https://github.com/Yukazi-git/Skyrim-Gun-Framework/releases/download/v0.18.1/SGF-v0.18.1-FOMOD.zip) | 必装。框架运行库、枪械 HUD、三种击杀徽章和命中提示音 |
| [**枪械精通** · 3.18 MiB](https://github.com/Yukazi-git/Skyrim-Gun-Framework/releases/download/v0.18.1/SGF-Mastery-v0.18.0-FOMOD.zip) | 可选。独立的经验成长配置、四条技能分支和 F7 面板入口 |

> [!IMPORTANT]
> **枪械与弹药由兼容武器包提供。** 单独安装框架后，背包里不会多出枪。请用上表中的 FOMOD 安装包。GitHub 自动生成的 *Source code* 压缩包只包含仓库文件。

[全部发行文件](https://github.com/Yukazi-git/Skyrim-Gun-Framework/releases/tag/v0.18.1) · [SHA-256 校验值](https://github.com/Yukazi-git/Skyrim-Gun-Framework/releases/download/v0.18.1/SHA256SUMS.txt) · [安装与升级说明](docs/RELEASE-v0.18.1.md)

## 制作你的第一把 SGF 武器

两条路线都用半自动能量枪 **Aster（星芒）** 练习。下载[教学文件](docs/authoring/aster/)后，用 Python 3.10 或更高版本就能先验证配置。进游戏前还需制作自己的 ESP、模型和音效。

| 选择路线 | 简体中文 | English |
| --- | --- | --- |
| 自己建立插件记录、整理模型和调试动作 | [手工制作教程](docs/authoring/manual.zh-CN.md) | [Manual walkthrough](docs/authoring/manual.md) |
| 用 AI 辅助配表、核对引用和验证修改 | [AI 辅助教程](docs/authoring/ai.zh-CN.md) | [AI-assisted walkthrough](docs/authoring/ai.md) |

## 用 MO2 安装

1. 完整安装 SKSE64 2.0.20 和配套脚本，通过 SKSE 启动游戏。
2. 安装 SGF 主包，在安装器中选择一种击杀徽章，启用 `SGF.esm`。
3. 安装兼容的武器包及其前置。需要物品栏枪械分类和图标时，再安装 SkyUI 和 Inventory Injector。
4. 想使用技能树时，将枪械精通单独安装为一个模组。默认选项只用 F7，无须额外的技能菜单。
5. 在 MO2 的**数据**页检查 `SKSE/Plugins/SGF.Core.dll` 和 `SKSE/Plugins/SGF.Skyrim.dll`。默认让 0.18.1 主包提供这两个文件。如果武器包需要定制的 `SGF.Skyrim.dll`，请使用已集成此次修复的版本，并让它覆盖主包。保留旧的定制版会让修复失效。

**旧版升级**　先备份 MO2 配置以及同名的 `.ess` 和 `.skse` 文件。将新版装入独立目录，用配置副本测试，保存前检查是否缺少旧档依赖的插件。旧目录中的 `Weapons/mastery.ini` 不再启用技能树。

## 游戏内体验

| 系统 | 表现 |
| --- | --- |
| 弹药与换弹 | 每把枪单独记录弹药。装入新弹匣前打断换弹，弹量保持原值。装入后再打断，新弹药已经生效。 |
| 射击与弹道 | 支持半自动、点射和全自动。武器作者可以选择射线或投射物，分别调整散布与后坐力。 |
| 瞄准镜 | 使用支持变倍的瞄准镜时，滚动鼠标滚轮可选择 2、4、6、8 倍。镜外视野保持原样，镜内取样放大，细节取决于画面分辨率。 |
| 右键模式 | 同时支持机瞄和右键技能的武器，拔出后可在空闲时按未被占用的 **Home** 切换。安装精通后，在 **F7** 面板内按 **Home**。 |
| 武器动作 | 武器包提供第一、第三人称姿势，以及切枪、装填、检视和机械部件的动作时序。 |

### 选择击杀徽章

![三种击杀徽章和不同连杀数的显示效果](assets/sgf-medals.png)

从左到右依次为**折翼军衔、星轨金章、翡翠晶盾**。三种样式默认都按 10 秒计算连杀。准星、命中标记和 HUD 可在 `SKSE/Plugins/SGF/FirearmHUD.ini` 中调整。

### 枪械精通

拔出兼容枪械后按 **F7**，用方向键选择天赋，按 **Enter** 学习。每 10 级获得 1 点天赋，精准、火力、战术、重型四条路线共用点数。

从 1 级升到 2 级需要 **12 点经验**。默认每秒最多获得 1 点命中经验，每个敌人一轮战斗最多提供 8 次有效命中，首次击杀另加 2 点。主弹命中后立即由附加效果补刀，合计获得 3 点。只有经过 SGF 确认的敌对目标实际掉血才计入。成长参数在 `SKSE/Plugins/SGF/Mastery/mastery.ini` 中调整。

<details>
<summary>如何启用五角星或锻莫齿轮的技能轮播入口</summary>

这两种入口需要 Custom Skill Menu、Custom Skills Framework、JContainers SE、SkyUI 和 ConsoleUtil SSE Extended。启用 `metaSkillMenu.esp` 和 `SGFMastery.esp`，让 `SGF.esm` 排在 `SGFMastery.esp` 之前。轮播入口与 F7 共用同一份进度。

</details>

## 反馈与作者接入

本版通过离线检查。不同整合包、画面设置及已有存档中的实际效果仍需验证。遇到问题时，请在[问题反馈](https://github.com/Yukazi-git/Skyrim-Gun-Framework/issues/new?template=bug-report.md)里填写版本和复现步骤，上传日志前请隐去个人信息。

武器作者可以用中文或英文[提交接入建议](https://github.com/Yukazi-git/Skyrim-Gun-Framework/issues/new?template=weapon-feedback.md)。例如制作逐发装填的霰弹枪时，可以描述玩家在装入第二发后立即开火，接下来期望看到的动作和剩余弹量。

本次公开框架运行库和可选扩展。核心源码、作者工具（SDK）及私测武器包暂未公开。仓库[许可证](LICENSE)与独立武器资源的授权各自适用。主包三份提示音的来源收录在 `Sound/FX/SGF/Feedback/ASSET_LICENSES.md`。
