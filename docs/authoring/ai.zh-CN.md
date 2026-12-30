# 用 AI 辅助制作 SGF 武器

[English](ai.md) · [手工制作全流程](manual.zh-CN.md) · [框架首页](../../README.zh-CN.md) · [练习文件](aster/)

本教程让你和 AI 一起做一把虚构的能量枪 **Aster（星芒）**。第一轮验证 12 发半自动版本。第二轮只改弹容，预先算出应看到的变化，再用结果检查 AI 有没有多改。你可以用能读写本地文件的编程助手，也可以在普通聊天中粘贴文本，由自己执行命令。

适用 **SGF 0.18.0、Windows x64、Skyrim SE 1.5.97、SKSE64 2.0.20**。下列提示词可分段复制。每轮结束先看输出，再决定要不要进入下一轮。

## 1　给 AI 一份可核对的工作目录

下载 [main 分支 ZIP](https://github.com/Yukazi-git/Skyrim-Gun-Framework/archive/refs/heads/main.zip)，解压后复制 `docs/authoring` 到独立工作目录。以里面的 `aster` 为命令工作目录。另从 [Release](https://github.com/Yukazi-git/Skyrim-Gun-Framework/releases/tag/v0.18.0) 安装主包。安装好 Python 3.10 或更高版本。没有模型和 ESP 也能先做第 2、4 步的配置练习。

| 你交给 AI 的内容 | 让它解决的问题 |
| --- | --- |
| [手工教程](manual.zh-CN.md)、[参数表](aster/aster.json)、[生成脚本](aster/build.py)、[检查脚本](aster/check_esp.py) | 本版到底读取什么，哪些参数可以改 |
| 你的插件文件名、记录类型、本地编号和关键词清单 | 核对 SGF 会绑定到哪把武器、哪种弹药 |
| 两个视角的模型节点树、局部坐标、音效相对路径 | 检查挂点、握点、照门和声音链 |
| 每次只包含一个问题的截图、步骤、实际数值 | 找到下一次最小改动和复测方法 |

只提供有权使用的资料。使用在线 AI 时，可仅提交去除个人路径的文本表格和截图。源码、账号凭据、整合包、第三方付费模型和存档不需要上传。

**第一段提示词**

```text
你是我的 SGF 0.18.0 武器制作助手。本次只处理 Aster 教学项目。
先读 ../manual.zh-CN.md、aster.json、build.py、check_esp.py。
请按“已从文件确认 / 需要我测量 / 需要进游戏验证”列出清单。
列出七条 ESP 记录及引用关系。逐条指出证据来自哪个文件或哪个字段。
示例编号不等于我的实际编号，未知项保留为待确认。
只读检查，先不改文件。不要修改游戏、MO2、原插件、框架 DLL 或存档。
没有工具执行权限时，给出我能自己执行的命令，并把状态标记为未执行。
```

合格的回答应区分框架运行库、作者自己的 ESP 和四份配置。若它提出把 JSON 放入游戏就完成注册，或要运行项目里找不到的编译器，先让它指出读取入口。公开版的练习从目录中现有脚本开始。

## 2　先跑原样基线

**第二段提示词**

```text
使用 Python 3.10+ 和标准库，在 aster 目录原样构建 aster.json。
运行 build.py 写入全新目录 baseline，然后用 --check 复核。
如果目录已存在就停下，保留旧结果。不得下载依赖或运行未知程序。
列出四份产物的名字、字节数、对应功能和实际命令输出。
说明哪些内容还没做。不要声称已生成 ESP、验证画面或运行 Skyrim。
```

你也可以自己在 PowerShell 执行。若命令已由助手成功执行，只需重跑带 `--check` 的一行。

```powershell
py -3 build.py aster.json baseline
py -3 build.py aster.json baseline --check
```

原样文件按 `.sgfp / .sgh / .sgm / .ini` 排列，大小为 **237 / 336 / 760 / 252 字节**。在 `baseline/SKSE/Plugins/SGF/Weapons/` 下应看到四个 `workshop.aster` 文件。若这一步失败，先解决 Python 版本、目录和输入格式问题，无须进游戏。

## 3　你做记录和模型，AI 对照引用

按[手工教程第 2、3 步](manual.zh-CN.md)建立普通 ESP 和两份 NIF。要从零开始，先做外壳、独立弹匣和滑块，暂缓专属手臂与粒子。用 SSEEdit 和 NifSkope 记录实际值，再把下面的占位内容替换掉。不能只凭一张截图确定三维坐标。

```text
插件名 = <实际普通 ESP 文件名>
主文件 = <实际列表>
WEAP = <本地六位十六进制>, ETYP = <槽位>, WNAM = <STAT>, KWDA = <关键词>
MISC = <本地编号>, KWDA = <关键词>
STAT = <本地编号>, MODL = <第一人称模型路径>
SPEL = <同一插件的备用法术编号>
ARTO = <本地编号>, MODL = <效果模型路径>
SOUN = <本地编号>, SDSC = <SNDR>
SNDR = <本地编号>, ANAM = <声音相对路径>
1P 节点树 = <从第一人称 NIF 记录>
3P 节点树 = <从第三人称 NIF 记录>
同一武器局部空间的 grip / support / rear / front = <四组三维坐标>
```

**第三段提示词**

```text
根据我提供的实测表和手工教程逐项对照，先列出冲突和缺失值。
若有未决值，停在报告阶段。只在数据齐全时生成 my_weapon.json，
保留 aster.json。只填 build.py 支持的字段，不修改脚本来掩盖错误。
特别检查 WEAP 的 SGF 两个关键词、MISC 弹药、SPEL、SOUN 与 SNDR 方向、
WNAM 指向的 STAT，以及两个视角的 SGF_Rig / SGF_Mag / SGF_Bolt。
检查记录是本插件新建的，引用用本地 ID。列出你无法读取的资产。
```

手动打开结果检查 `id`、`plugin`、`forms` 和坐标。为自己的包选唯一 ID。练习仍用 `workshop.aster` 时不要启用第二份同 ID 配置。把第三条命令里的路径替换为实际路径。

```powershell
py -3 build.py my_weapon.json my_build
py -3 build.py my_weapon.json my_build --check
py -3 -B check_esp.py my_weapon.json ".\WorkshopAster.esp"
```

检查脚本只支持本练习的普通双手 ESP 子集。缺少文件时先补齐记录，遇到压缩或不支持的结构时用 SSEEdit 复核。通过检查仍需人工确认贴图、音频能否读取，以及机瞄能否对齐。

## 4　只改一个变量，确认 AI 没改错

这一轮使用原样的 `aster.json` 和 `baseline`。你自己的成品项目保持不动。

**第四段提示词**

```text
把 aster.json 复制成 aster16.json，只把 capacity 从 12 改为 16。
先告诉我预计会变化的文件、首次装备时 36 发的 HUD 数值，以及开一枪再换弹的结果。
不要动 rpm、伤害、坐标、编号和动作。构建到 build16，并运行 --check。
列出两份 JSON 的差异，再逐文件计算 SHA-256。若有预期外的变化，请停下解释。
```

不用 AI 也能复核。若尚未创建 `aster16.json`，复制原文件后只改这一处。若已有输出目录，只执行检查与比较。

```powershell
py -3 build.py aster16.json build16
py -3 build.py aster16.json build16 --check
Get-FileHash -Algorithm SHA256 -Path '.\baseline\SKSE\Plugins\SGF\Weapons\*','.\build16\SKSE\Plugins\SGF\Weapons\*' | Format-List Path,Hash
```

**标准答案**　只有 `.sgfp` 的哈希变化。两份文件可能一样大，所以仅看大小不够。`.sgh`、`.sgm` 和 `.ini` 应逐字节相同。新角色每次都从 36 发开始，单独启用一个版本。

| 操作 | 12 发基线 | 16 发实验 |
| --- | --- | --- |
| 首次装备 | `12 / 24` | `16 / 20` |
| 长按左键 0.6 秒再松开 | `11 / 24` | `15 / 20` |
| 按 H 等到完成 | `12 / 23` | `16 / 19` |
| 按 `]` 检视并回正 | `12 / 23` | `16 / 19` |
| 打空，再按 H 换弹 | `12 / 11` | `16 / 3` |

这些数字已用发布版 Core 和模拟宿主离线复核。已有枪械实例可能保存旧弹量，所以不要用旧档当前弹匣直接判断新容量。

## 5　让 AI 根据故障缩小范围

按[手工教程第 5、6 步](manual.zh-CN.md)打包并在独立配置中测试。先核对 MO2 最终文件提供者，再分析一次失败。下面是一个可直接改写的例子。

```text
现象：HUD 正常，开火从 12/24 变为 11/24，滑块有动作，但没有枪声。
我的实际证据：<填写 SOUN、SDSC、SNDR、ANAM、WAV 和 MO2 来源>。
请按出现概率列三项检查，每项写出支持证据、如何排除和最小修复。
先检查动作声音事件到 SOUN、SNDR、文件的路径。
一次只建议一项改动，附上恢复方法。不能访问的文件不要推断成已通过。
```

若只改了声音文件，射速或伤害也跟着变化，就回到上一份构建逐项比较。若是 `Missing or invalid weapon binding`，先查注册和插件记录。若是右键无响应，查有效 SGM、INI 和输入映射。每次修改后完整重启游戏再比较。

## 6　交付前做最后一次人工判断

让 AI 整理一份文件清单、依赖、取得方式、复现步骤以及“已执行 / 预期 / 未测”的验收表。你负责确认许可、第一和第三人称动作、实际命中、音效、菜单退出、收枪恢复与读档。仅打包你的 ESP、资源和四份有效配置。不要混入主包 DLL、整个练习目录、备份、个人路径或测试存档。
