# 天际枪械框架 · Skyrim Gun Framework

[English](README.md) · **简体中文**

**SGF 0.16.5**　开发预览　·　Windows x64　·　Skyrim SE 1.5.97　·　SKSE64 2.0.20

SGF 让《上古卷轴 V：天际》特别版的武器作者用同一套射击、弹药和存档逻辑制作不同的枪。比如，制作一把手枪时，可以单独调整握把上的双手位置、套筒后坐和空仓换弹时机。换成步枪时，可以更改射速、连射轨迹和托枪位置，同时保留原有的输入、弹量面板和专精进度。

**只安装 Core 不会获得枪械。** 玩家还需要一个兼容的武器包。仓库提供运行库源码、作者工具和虚构配置示例。六枪私测整合包、第三方武器资产及击杀美化素材另行管理。

| 我想做什么 | 从这里开始 |
| --- | --- |
| 在游戏里使用已有武器 | [安装与升级](#install) · [默认操作](#keys) |
| 先试做一把枪 | [编译第一份配置](#example) · [接入游戏](#author) |
| 编译或修改框架 | [工程结构](#structure) · [从源码构建](#build) |
| 查找异常或提交问题 | [验证与排查](#qa) · [贡献与授权](#license) |

<a id="structure"></a>
## 工程结构

| 组件 | 职责 |
| --- | --- |
| [SGF-Core](SGF-Core/README.md) | `SGF.Core.dll` 读取武器配置并推进射击、弹药和动作状态。`SGF.Skyrim.dll` 负责游戏输入、角色、命中、表现和存档。共享主文件为 `SGF.esm`。 |
| [SGF-SDK](SGF-SDK/README.md) | 提供配置编译器、绑定与姿态工具、检查器、C++ 头文件、离线测试台及示例。 |
| 独立武器包 | 作者提供插件记录、模型、纹理、动作、声音和同名配置文件。各武器包共用一份 Core。 |

版本号 0.16.5 用于整套工程。原生 C 接口当前为 ABI 4，武器包格式为 SGF4，作者 JSON 的 `format` 为 1。升级时请分别核对这三个值。

## 玩家能体验到什么

- **射击与换弹**　支持半自动、自动和三连发。把换弹时长与弹药实际入匣的时刻分开设置，可以区分余弹换弹、打空换弹以及中途取消。
- **瞄准与后坐**　腰射和机瞄使用各自的参数。举瞄时可以移动，新的冲刺请求会被拦下。镜头抬升、武器与双臂后坐、随机散布及连续射击轨迹可分别调整。
- **动作**　切出、检视、换弹和射击可同步驱动手臂、手指、弹匣和枪机。手枪可单独设置双腕与 30 个指节。第三人称在举瞄时提高持枪位置，冲刺时放低。动作细节取决于武器包提供的轨道。
- **命中与伤害**　可选即时射线、带飞行时间和下坠的投射物，或旧版法术发射。新伤害规则支持部位、距离及目标分类。普通枪弹默认对已识别的普通头部造成三倍伤害，巨龙、巨人和巨魔头部为四倍。喷流和爆炸使用独立规则。
- **反馈**　右下角显示枪名、弹匣、备弹和模式。可配置动态准星、命中与击杀提示、枪口效果和抛壳。弹壳落地声默认关闭。未配置专用轮廓的枪使用通用图标。

<a id="install"></a>
## 安装与升级

| 功能 | 所需环境 |
| --- | --- |
| 核心运行库 | Windows x64、Skyrim Special Edition **1.5.97** 和 **SKSE64 2.0.20**。当前原生宿主检查运行时版本，尚不支持 AE 1.6.x 或 VR。 |
| 带动作替换的武器包 | 按武器作者要求安装相应版本的 Open Animation Replacer（OAR）、Address Library 和配套动作。 |
| 物品栏枪械分类 | 需要 SkyUI 和 Inventory Injector。缺少物品栏适配时，先核对界面，不能只凭物品图标判断枪械能否工作。 |
| 枪械精通的轮播入口 | 额外安装兼容的 `SGFMastery.esp` 和图标资源。测试环境使用 Custom Skill Menu 1.1.7、Custom Skills Framework 2.0.2、JContainers SE 4.1.13、SkyUI 和 ConsoleUtil SSE Extended。仅用 F7 时无需这个入口。 |

1. 建议使用 MO2 独立配置，备份测试存档的 `.ess` 与同名 `.skse`。退出游戏后停用旧版运行库、同名旧脚本和旧测试宿主。
2. 安装匹配的 Core 成品，或将本地构建的 `SGF-Core/build/Data` **里面的内容**作为模组根目录。确认根目录能直接看到 `SGF.esm`、`SKSE`、`Scripts` 和 `Interface`。
3. 安装兼容武器包，确保 `SGF.esm` 排在依赖它的武器插件之前。若使用自带 Core 的整合包，只保留一份运行库。源码压缩包不能直接作为游戏模组安装。
4. 从 SKSE 启动游戏，按武器包说明取得枪和对应弹药，右手装备并拔出。先观察 HUD，再试射、换弹和切换视角。
5. 升级时同时更新 DLL、主文件、脚本、HUD 和配置。回退时恢复对应模组组合和备份存档，避免混用不同版本的进度数据。

<a id="keys"></a>
## 默认操作

| 输入 | 效果 |
| --- | --- |
| 鼠标左键 | 依当前射击模式开火 |
| 按住鼠标右键 | 支持机瞄的武器进入瞄准，松开退出 |
| `H` / `]` | 换弹或完成上膛 / 检视 |
| `K` / `L` | 检查弹匣 / 检查膛内状态 |
| `N` / `Backspace` | 模拟或解除卡壳 / 中断允许取消的动作 |
| `F7` | 持枪打开或关闭枪械精通 |
| 方向键 / `Enter` | 在精通面板选择节点 / 投入一点 |
| `Home` | 持枪从 F7 面板切换机瞄或右键技能，仅适用于声明相应技能的武器 |
| `Backspace` / 连按两次 `Delete` | 调试面板退一点 / 重置分配，需启用自由洗点 |

右键技能和鼠标侧键近战均提供事件接口，具体技能、刺刀或枪托动作由武器作者实现。切换右键模式后，两种操作互斥。

### 枪械精通

枪械等级独立于角色等级。普通配置从 1 级开始，每 10 级获得 1 点，最多 10 点。各路线的节点分别在 10、20、40、80 级开放，首层可在 30 级再升一次。

| 分支 | 适合的打法 |
| --- | --- |
| 精准 | 更快举瞄，停火屏息后打出准确首发 |
| 火力 | 控制横向偏移，缩短点射回正时间并强化持续射击 |
| 战术 | 加快余弹换弹，强化移动瞄准和冲刺后的首次举瞄 |
| 重型武器 | 加快切出，强化持续喷流、火箭直击与范围效果 |

可以跨列投入点数。80 级专精四选一，100 级并已取得一项专精后，可再投入一点解锁**极速狂热**。有效命中充能，触发后 6 秒内射速提高 30%，符合条件的射击不耗弹，随后冷却 18 秒。空仓或卡壳仍要处理。`SoulCasket=1` 或 `Fever=0` 的武器不参与。

普通配置关闭百级调试与自由洗点。开发测试时，可在 `SKSE/Plugins/SGF/Weapons/mastery.ini` 中把 `Development`、`Level100` 和 `FreeReset` 设为 `1`。调试和普通进度分别保存。可选轮播与 F7 打开同一棵树。详见[成长与天赋数值](SGF-Core/docs/0.16.md)。

<a id="example"></a>
## 作者快速开始

有 Python 3.12 即可先试编译示例。以下 PowerShell 命令从仓库根目录运行，使用全新的临时目录。`cove.lark` 是虚构的 15 发半自动手枪，插件编号是占位值。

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

正常情况下会列出 `cove.lark.sgfp`、`cove.lark.sgh` 和 `cove.lark.sgm`。构建 SDK 后还可以打开 `SGF-SDK/build/SGF-Lab.html`，导入 `.sgfp`，检查连发、空仓与换弹时序。试把示例的 `fire.capacity` 改成 17，重新编译后验证弹匣上限是否随之变化。离线测试台不会加载 Skyrim 的模型、动画或插件记录。

<a id="author"></a>
## 从配置到可装备的武器

1. 以 `SGF.esm` 为主文件创建常规 ESP。当前宿主只绑定玩家右手，同一把枪的 WEAP、MISC 弹药与 SPEL 发射记录应在同一个 ASCII 文件名的常规 ESP 内。暂不支持 ESL 编号、跨插件弹药或 NPC 自动接管。
2. 为 WEAP 添加 `SGF_WeapTypeFirearm` 及 `SGF_FirearmOneHand` 或 `SGF_FirearmTwoHand`，为弹药添加 `SGF_FirearmAmmo`。分类号 1001 和 1002 仅供 SGF 查询，不能写入 Skyrim 原生动画字段。
3. 使用唯一的小写点分 ID，最多 47 个 ASCII 字节。把示例中的 `CoveLark.esp|000820` 等引用替换为实际记录。绑定文件的 `spell` 使用本地编号的十进制值，例如 `0x822` 对应 `2082`。
4. 将同一武器的文件平铺到 `Data/SKSE/Plugins/SGF/Weapons/`。不要再创建以枪名命名的子目录。修改后重启游戏。

| 同名文件 | 用途 |
| --- | --- |
| `.sgfp` 与 `.sgh` | 玩法配置和 Skyrim 绑定。游戏接入需要两者 |
| `.sgm` | 切出和枪件曲线、后坐及声音标记 |
| `.sga` | 第一、第三人称的手臂、手指与枪件轨道，需配套 `.sgm` |
| `.sgr` | 枪种分类，影响连续射击行为 |
| `.ini` | 宿主输入、瞄准、运动、伤害、效果与技能开关 |

手枪可在 `[Aim]` 启用 `PistolGrip=1`，配置 `HipRear`、`[PistolGrip]` 双腕和指节。第三人称额外启用 `[Movement] ThirdPersonArmGrip=1`。先在腰射和机瞄两个位置核对照门、手腕和握把，再测试换弹、检视与冲刺结束时的过渡。外部资产需要适配目标骨架、坐标和时间轴。

[配置格式](SGF-SDK/docs/author.md) · [动作轨道](SGF-SDK/docs/presentation.md) · [机瞄与握姿](SGF-SDK/docs/aim.md) · [弹道](SGF-SDK/docs/ballistics.md) · [伤害](SGF-SDK/docs/damage.md) · [特效](SGF-SDK/docs/effects.md) · [近战事件](SGF-Core/docs/melee-request.md)

<a id="build"></a>
## 从源码构建

保持 `SGF-Core` 与 `SGF-SDK` 两个目录相邻。测试环境使用 Windows x64、Python 3.12、Zig 0.13.0 和 Node.js。请替换示例中的本机路径，并为 Core 指定空的或尚未创建的输出目录。

- 仅运行离线回归可执行下方 `tests/verify.py`。仅构建离线测试台可运行 `SGF-SDK` 的 `tools/build.py` 并省略 `--sdk`。
- 构建游戏运行库需要 SKSE 2.0.20 的完整源码。构建命令的 `--sdk` 指向含 `skse64` 和 `skse64_common` 的目录。Papyrus 编译器旁应有 `PapyrusAssembler.exe`，声明目录应包含游戏及 SKSE 的脚本声明和 `TESV_Papyrus_Flags.flg`。
- Core 默认复制已有 HUD。只有重建 HUD 时才需要额外的字体、Pillow、Java 和 FFDec。详见 [HUD 构建说明](SGF-Core/host/hud/README.md)。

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

安装产物位于 `SGF-Core/build/Data`。SDK 的 `build` 目录用于开发和测试。准备好自己的武器包后，可以运行下列只读检查。

```powershell
python -B SGF-SDK/tools/check_firearm.py "MyWeapon/Data" --core "SGF-Core/build/Data" --skyrim
```

返回码 `0` 表示已检查项通过，`1` 表示数据错误，`2` 表示超出检查器支持范围。检查器只支持部分游戏记录和松散文件。它无法代替对动画、声音、菜单和存读档的实机检查。

<a id="qa"></a>
## 验证与排查

| 现象 | 先检查 |
| --- | --- |
| 装备后没有反应 | 核对运行时、两个 DLL、ESP、武器 ID 与同名绑定。重复 ID 或武器引用会导致冲突条目被跳过。单批有效配置上限为 256。 |
| 右键不举瞄 | 检查武器是否开启机瞄、是否选择了右键技能、游戏映射和 `ExclusiveFire`，再核对准星与照门坐标。 |
| 弹量面板不显示 | 核对 `Scripts/SGF_Player.pex`、`Interface/SGF/FirearmHUD.swf` 和 `SKSE/Plugins/SGF/FirearmHUD.ini` 的实际提供者。 |
| 同型号枪共用弹量 | 只有游戏提供了可区分的实例编号才会独立保存。没有可用编号的副本共用匿名状态。参阅[逐件存档说明](SGF-Core/docs/instances.md)。 |
| 退出游戏时崩溃 | 保留异常偏移、完整调用栈和 OAR 版本。仅在调用栈匹配时参考[旧版退出诊断](SGF-Core/docs/SGF-0x132BEF-OAR退出诊断.md)。 |

建议在独立配置依次测试空手、拔枪、两种视角、行进机瞄、冲刺后静止、换弹后跳跃、检视、物品栏装备与卸下、存读档和退出。报告问题时附上版本、重现步骤、预期与实际结果及已去除个人信息的日志。姿态问题请标明视角、骨架和动作替换模组。

<a id="license"></a>
## 贡献与授权

欢迎提供最小复现、兼容性报告、文档修正和独立编写的代码。提交前请确认资源来源，尽量为行为变更补充离线测试，并注明实机验证范围。不要提交游戏本体、其他作者的模组包、私测样枪、录音、存档或本机路径。

代码授权以仓库根目录的 `LICENSE` 为准。若尚未添加许可证，请先取得许可再复制、修改或分发。三段基础反馈音效的单独授权见[素材来源记录](SGF-Core/assets/feedback/ASSET_LICENSES.md)。作者自行提供的武器资产适用各自的许可。

**后续计划**　继续完善第三方武器接入、跨骨架验证与自动化测试。导师服务、套装抽取和具体装备技能不包含在当前框架中。
