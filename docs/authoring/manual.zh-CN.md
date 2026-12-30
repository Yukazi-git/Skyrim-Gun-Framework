# 手工制作第一把 SGF 武器

[English](manual.md) · [AI 辅助教程](ai.zh-CN.md) · [框架首页](../../README.zh-CN.md) · [教学文件](aster/)

这次做一把虚构的双手能量枪 **Aster（星芒）**。先把 36 发弹药变成 HUD 上的 `12 / 24`，再接入射击、检视、换弹和机瞄。每一步都有可以单独检查的结果。

适用 **SGF 0.18.0、Windows x64、Skyrim SE 1.5.97、SKSE64 2.0.20**。全程由你设计记录、模型和参数。两个 Python 脚本只负责写配置和检查引用。用不到内部 SDK，也不用编译 DLL。

> [!IMPORTANT]
> [练习目录](aster/)提供参数和教学脚本，不含成品 ESP、模型、贴图、音效或手臂动画。只想先学注册和配表，可以做第 1 步和第 4 步的前两条命令。进游戏前必须完成第 2、3 步。准备一个独立 MO2 测试配置和临时角色，保留原存档。

## 1　先生成四份配置

安装 [SGF 主包](https://github.com/Yukazi-git/Skyrim-Gun-Framework/releases/tag/v0.18.0)，启用 `SGF.esm`。第一轮先关闭可选枪械精通，减少变量。准备 Python 3.10 或更高版本、[xEdit 的 SSEEdit 模式](https://tes5edit.github.io/docs/3-basicuse.html)和 [NifSkope](https://github.com/niftools/nifskope/releases)。也可以用 Creation Kit 建立记录，再用 SSEEdit 复查。

下载 [main 分支压缩包](https://github.com/Yukazi-git/Skyrim-Gun-Framework/archive/refs/heads/main.zip)，解压后把 `docs/authoring/aster` 复制到可写的工作目录。教学文件位于 main 分支，原始 v0.18.0 标签中没有这套教程。请用单独的 Release 安装框架。

在含 [aster.json](aster/aster.json)、[build.py](aster/build.py)、[check_esp.py](aster/check_esp.py) 的目录打开 PowerShell。下面使用 `py -3`，若你安装的是 `python` 命令，可替换此前缀。

```powershell
py -3 --version
py -3 build.py aster.json build
py -3 build.py aster.json build --check
```

第一条构建命令只接受**尚不存在**的输出目录。第二条重新计算文件并逐字节比对，不会写入。原样练习应看到四行 `OK`，文件位于 `build/SKSE/Plugins/SGF/Weapons/`。

| 文件 | 原样字节数 | 用途 |
| --- | ---: | --- |
| `workshop.aster.sgfp` | 237 | 内部 ID、射速、弹容、动作时序、节点和记录引用 |
| `workshop.aster.sgh` | 336 | 宿主绑定、发射法术、握点和支撑点 |
| `workshop.aster.sgm` | 760 | 武器节点动作和单次开火声音事件 |
| `workshop.aster.ini` | 252 | 输入、即时命中、伤害与照门坐标 |

改名或调整数值后字节数可以改变。`--check` 只检查这四份文件，不读取 ESP，也不证明游戏会加载它们。**不要将 JSON 改名为 SGFP**。运行库扫描二进制配置，JSON 只供教学脚本使用。

## 2　建立你的插件

从 MO2 启动 SSEEdit，载入 `Skyrim.esm` 和 `SGF.esm`。创建普通、未勾选 ESL 的 `WorkshopAster.esp`，确认两者都在它的主文件列表中。可在目标插件内新建记录，或用 `Copy as new record into…` 基于适合的记录新建，给每条记录唯一的 EditorID。只保存自己的插件。已有条目的覆盖记录会沿用原来的身份，本例需要自己插件里的新记录。

先把下表当作记录清单。**软件自动分配了不同编号时，保留实际编号并改 JSON。** 不必为了匹配教材而重排已有插件。示例中 `WEAP` 的完整编号若显示为 `05000810`，普通 ESP 的本地编号就是 `000810`。将六位十六进制字符串写到 `forms.WEAP`，不要写 `05`、`0x` 或 EditorID。轻插件的编号规则不同，本练习只处理普通 ESP。

| 记录 | 示例本地 ID | 示例 EditorID | 在编辑器中完成的设置 |
| --- | --- | --- | --- |
| STAT | `000812` | `WA_AsterFirst` | `MODL` 指向第一人称 NIF |
| WEAP | `000810` | `WA_Aster` | 名称 Aster，`MODL` 指向第三人称 NIF，`WNAM` 选上面的 STAT，`ETYP` 选 [RightHand](https://papyrus.bellcube.dev/skyrimse/script/weapon/function/setequiptype/) |
| MISC | `000811` | `WA_AsterCell` | 名称 Aster Cell，作为可堆叠消耗品，给它一个物品模型。原版箭矢使用的 AMMO 类型不适用 |
| SPEL | `000814` | `WA_AsterShot` | 本插件内的有效备用法术。练习时用无伤害、无持续副作用的效果，避免另挂一套开火伤害 |
| SNDR | `000816` | `WA_AsterReport` | 配置声音描述符，使用自己的短音效，如 `fx\WorkshopAster\Fire.wav`，核对声音类别和输出模型 |
| SOUN | `000815` | `WA_AsterFire` | `SDSC` 指向上面的 SNDR。教学动作轨道触发这条 SOUN |
| ARTO | `000813` | `WA_AsterFlash` | `MODL` 指向有效的视觉效果模型。登记闪光引用本身不会生成枪口粒子 |

**给武器和弹药加关键词。** 在 KWDA 中选取 `SGF.esm` 已有的 KYWD 引用。不要在自己的插件里创建同名关键词。

| 对象 | 应有的 SGF 关键词 | 在 SGF.esm 中的本地 ID |
| --- | --- | --- |
| WEAP | `SGF_WeapTypeFirearm` 和 `SGF_FirearmTwoHand` | `000800` 和 `000801` |
| MISC | `SGF_FirearmAmmo` | `000803` |

双手指 SGF 的握持分类，武器仍装备在右手。练习用中性的 Staff 动画类型作为载体，原生基础伤害设为 0，清除复制时带入的附魔、自动施法、原武器脚本及多余攻击音。不要改玩家的全局行为。若改做单手枪，用 `SGF_FirearmOneHand`（`000802`）替换双手关键词。两种握持关键词同时存在或同时缺失，控制器都不会接管。本例的检查脚本专测双手版。

同一插件必须能解析 WEAP、MISC 和 SPEL。即时命中模式也会在装备时检查 SPEL。`STAT` 的关联在 ESP 的 `WNAM` 中完成，JSON 的 STAT 值用于复查。游戏里 HUD 名称来自 WEAP 显示名，修改 JSON 的 `label` 不会给物品改名。

## 3　安排第一、第三人称模型

用自己制作或获准使用的 Skyrim SE NIF。先在两个视角放同一份简单模型也可以。把游戏的挂接根节点保留在外层，根节点下按下图放置可驱动的节点。括号内容是说明。

```text
Weapon model root
└─ SGF_Rig
   ├─ Body             (固定外壳)
   ├─ SGF_Mag          (仅挂可拔出的弹匣)
   ├─ SGF_Bolt         (仅挂机械滑块)
   ├─ SGF_Muzzle       (前端发射点)
   └─ SGF_Sight        (照门参考点)
```

- 在 NifSkope 中分别展开两份模型，核对名字和父子关系。弹匣和滑块的网格必须跟随对应节点。若网格仍焊在主体上，空节点动了也看不见。
- 本例为 `SGF_Rig`、`SGF_Mag`、`SGF_Bolt` 写入零静止位移和单位旋转。把造型偏移放在子节点或网格中，三个驱动节点的静止缩放用 1。需要保留其他静止偏移时，连同脚本里的节点数据一起调整。
- 使用同一个武器局部坐标系，+Y 沿模型前方，+Z 朝上。量取 `grip`、`support`、`rear` 和 `front`，写成三个数字的数组。前两项不能重合。后两项决定机瞄轴线，`front` 的 Y 要大于 `rear`。仅移动模型里的照门节点不会自动更新 INI。
- 教学动作只驱动枪身、弹匣和滑块。它不提供独立手臂动作 `.sga`、专用待机、粒子层或武器剪影。原版握姿可能仍然可见。先确认机械动作，再为自己的骨架制作匹配的姿势。

## 4　让记录和参数一致

用实际文件名和编号更新 JSON。第一把练习枪用 `workshop.aster`，发布自己的项目时换成唯一的小写 ID，例如 `myatelier.comet`，同时给 ESP、EditorID 和资源目录独立命名。教学脚本限制 ID 最多 47 字符，要求包含点号，ESP 文件名使用简短英文。ID、武器引用和弹药引用在两个二进制文件中必须逐字一致，统一重新生成最可靠。

```powershell
py -3 build.py aster.json build02
py -3 build.py aster.json build02 --check
py -3 -B check_esp.py aster.json ".\WorkshopAster.esp"
```

第三条中的路径替换成你的实际 ESP 路径。它只读检查本教程的 7 条新记录、主文件、关键词、右手槽、模型字段、WNAM 和 SDSC。对超过 32 MiB、压缩目标记录、扩展字段或轻插件，请改用 SSEEdit 人工复查。即使通过，也要对插件运行 [Check for Errors](https://tes5edit.github.io/docs/7-mod-cleaning-and-error-checking.html)，并打开模型检查材质路径。两个脚本都不会创建 ESP。

| 想改变的表现 | 修改位置 | 如何确认 |
| --- | --- | --- |
| 弹容从 12 改为 16 | JSON 的 `capacity` | 新角色带 36 发，首次装备应显示 `16 / 20` |
| 半自动节奏 | JSON 的 `rpm` | 300 对应标称 200 毫秒间隔。长按仍只发一枪 |
| 基础伤害 | JSON 的 `damage` | 当前为 20。部位、护甲及其他修正会影响最终扣血 |
| 换弹时机 | `build.py` 中的 `numbers` 和弹匣轨道 `end` | 战术换弹 850 毫秒入匣、1300 毫秒结束。空仓 950 毫秒入匣、1450 毫秒就绪、1700 毫秒结束。修改时保持轨道和逻辑同步 |
| 检视角度 | `build.py` 中动作 1 的 `roll` | 中段输入 16 度，起止回到零。实际角度受握持轴约束，机瞄亦受角色骨架可达范围限制 |

这里 `[Ballistics] Mode=1` 选择即时命中，`[Damage] Mode=1` 启用部位伤害。不要把两个 Mode 混用。INI 的弹道数值用十进制整数，注释另起一行。弹道配置失效或缺少框架伤害法术时，宿主可能回退到备用 SPEL。此时本例可能只扣弹而无伤害。

## 5　安装到隔离配置

把最新构建目录里的 **SKSE 文件夹**、插件和自己的资源放在模组根目录。下面是 MO2 左侧一个模组内的目录，压缩时从这一层开始。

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

插件内的模型路径从 `Meshes` 下一级开始。校对声音文件时同理，从 `Sound` 下一级开始。不要套一层 `build02`，也不要把另一个旧构建复制进来。在 MO2 数据页确认四个文件直接位于 `SGF/Weapons` 下，框架 DLL 来自 0.18.0 主包。让 `SGF.esm` 先于 `WorkshopAster.esp` 加载，通过 SKSE 完整重启游戏。

## 6　用一组数字验收

在临时角色的控制台输入 `help "Aster" 4`。辨认输出中的 WEAP 与 MISC，再分别输入 `player.additem <WEAP完整编号> 1` 和 `player.additem <MISC完整编号> 36`。将尖括号及内容替换为当前实际完整编号。这里和 JSON 中的本地编号用途不同。关闭控制台，在右手装备并拔出武器。

| 依次操作 | 初始 12 发版本应有的结果 |
| --- | --- |
| 新角色首次装备，背包合计 36 发 | HUD 弹匣 / 备弹为 `12 / 24` |
| 按住右键再松开 | 进入并退出机瞄，弹量不变。检查照门是否居中 |
| 按住左键 0.6 秒再松开 | 半自动只发一次，`11 / 24`。检查滑块和声音 |
| 按 H，等动作结束 | `12 / 23`。背包总量仍为 35 |
| 按 `]`（美式键盘，扫描码 27） | 检视然后回正，弹量仍为 `12 / 23` |
| 逐发打空，再按 H | `0 / 23` → `12 / 11`。检查空仓收尾 |
| 收枪、切换视角、读回临时存档 | 检查移动、视角、输入恢复及弹量。切换普通武器时 SGF 应退出 |

上表的弹量、瞄准和动作状态已用公开版 Core 和模拟宿主离线复核。实际插件、模型、手臂、声音、伤害、菜单和存读档需要对你自己的武器进游戏确认。

## 7　按症状排查

| 现象 | 优先检查 |
| --- | --- |
| 有物品，没有 HUD | 右手装备、两条 WEAP 关键词、主包脚本和 HUD 最终文件来源 |
| `SGF \| Host unavailable` | SKSE 版本、两个 DLL 是否加载、是否有旧文件覆盖 |
| `SGF \| Missing or invalid weapon binding` | 插件名、三个必需记录类型和编号、SGH 文件名及内部 ID。重复 ID 或多个配置抢同一 WEAP 都可能被跳过 |
| 没有备弹 | 查 MISC 的实际数量和引用，确认没有误用 AMMO |
| 动作不动或右键无反应 | 核对 SGM、三个节点、`ExclusiveFire=1`、`[Aim] Enabled=1` 和前后坐标。默认左键映射 Right Attack/Block，右键映射 Left Attack/Block |
| 能开火，没有枪声或闪光 | 先查 SOUN → SNDR → WAV。闪光需自行接入效果。框架的命中、击杀反馈与武器开火声是不同事件 |
| 改完参数仍是旧值 | 比对 MO2 最终文件、旧配置、当前存档内已有弹匣状态。配置在启动时发现，完整重启再验收 |

**交付前**，为玩家写清楚武器和弹药的获取方式。如果不想依赖控制台，可在自己的插件中另做制作配方或商店投放。用全新 MO2 配置只装前置和你的包复测。压缩包不应带上框架 DLL、SGF.esm、测试存档、工作脚本和未获授权的素材。需要帮助时可[提交复现步骤](https://github.com/Yukazi-git/Skyrim-Gun-Framework/issues/new?template=bug-report.md)。
