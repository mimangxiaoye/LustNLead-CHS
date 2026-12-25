# Lust & Lead 简体中文汉化补丁

- **适用游戏版本**：`v0.0.1b` Alpha Supporter Build (Windows / Unreal Engine 5.6)
- **当前发布版本**：`0.0.3`
- **翻译方式**：使用 AI 进行翻译（翻译模型：`gemini4h` 和 `gemini4he`）
- **制作署名**：社区中文翻译补丁 by 迷茫小业 制作
- **开源协议**：MIT License（仅针对本仓库的汉化工具源码、脚本与译文映射数据）
- 


在这里单独声明一下，请宣传的话直接宣传我的页面而不是搞其他网盘搞整合包，否则遇到的任何问题本人概不负责，如果你是通过付费来到的此页面，那本人会狠狠嘲笑你，而不是帮助你。

## 更新0.0.4版本 补全了之前版本上有遗漏的翻译 如果对此翻译成功不满意或者你有更好的翻译，请提出来，我会在和你仔细交流之后修改
## 更新0.0.3版本 补全了剧情cg的全汉化
## 更新0.0.2版本，在主界面上的版本号后面增加了我的水印，避免出现某些问题。如果你不喜欢水印版本，可以在标签页面下载0.0.1版本

## 目前已知问题
1.尚未在其他电脑上测试，本人的电脑是win10。我没有另外一台设备进行测试。所以说如果下载出了报错请及时反馈我。
2.未参与人工精校，全程都在使用ai进行翻译，如介意请不要游玩

## 下载与安装说明

前往本仓库右侧 **[Releases](https://github.com/mimangxiaoye/LustNLead-CHS/releases)** 页面下载最新压缩包 `LustNLead_v0.0.1b_CHS_Patch_0.0.3.zip`。

**解压之后替换游戏文件就可以玩了。**

具体步骤：
1. 下载 `LustNLead_v0.0.1b_CHS_Patch_0.0.3.zip`。
2. 将压缩包解压到游戏根目录（即包含 `LustNLead` 文件夹和 `LustNLead.exe` 的目录）。
3. 如果系统提示是否替换文件，选择替换即可。
4. 直接启动游戏即可体验中文版。

## 卸载方法

删除游戏目录 `LustNLead\Content\Paks\` 下的以下 3 个文件即可恢复原版英文：
- `LustNLead-Windows_99_CHS_P.pak`
- `LustNLead-Windows_99_CHS_P.ucas`
- `LustNLead-Windows_99_CHS_P.utoc`

## 补丁内容

- 完整简体中文汉化（主菜单、公告、设置、HUD、武器轮盘、门锁/解锁提示、商店交易、教程、对话、任务与结算提示等）。
- 内置中文字体兼容重定向（重定向至引擎自带 `DroidSansFallback`，无需额外字体包）。
- 仅包含 3 个补丁文件，不修改任何原版游戏文件与代码逻辑。

## 仓库目录结构

```text
LustNLead-CHS/
├── data/
│   ├── patch_plan_all.json           # 全量 FText / 字符串汉化映射表（596 文件）
│   └── patch_plan_vo.json            # 过场剧情与角色语音字幕映射表（442 文件，544 条）
├── scripts/
│   ├── extract_texts.py              # 从提取后的 uasset/uexp 扫描待译文本
│   ├── build_batch1.py               # 批次 1 翻译映射生成脚本（UI/菜单/系统/道具等）
│   ├── build_batch2.py               # 批次 2 翻译映射生成脚本（对话/剧情/结算等）
│   ├── build_vo_plan.py              # 过场剧情与角色语音字幕翻译映射生成脚本
│   └── patch_kismet_textconst.py     # 蓝图 Kismet 字节码 EX_TextConst 等长替换脚本（35 条）
├── tools/
│   ├── uasset_tool/                  # 基于 UAssetAPI (UE 5.6) 的批量 FText 补丁工具
│   └── font_redirect_tool/           # 基于 UAssetAPI (UE 5.6) 的 IoStore 字体资产重定向工具
├── LICENSE                           # MIT 开源许可证
└── README.md
```

## 从源码自行构建

依赖环境：
- .NET 10 SDK（自动还原 NuGet 包 `UAssetAPI 1.1.0`）
- Python 3.x
- `retoc`（用于 UE 5.6 Zen IoStore 与 Legacy 资产互转）

构建步骤：
```powershell
# 1. 提取原版资产（UE 5.6）
retoc to-legacy --version UE5_6 "<游戏目录>\LustNLead\Content\Paks" .\legacy_ue56

# 2. 编译工具
dotnet build .\tools\uasset_tool\uasset_tool.csproj -c Release
dotnet build .\tools\font_redirect_tool\font_redirect_tool.csproj -c Release

# 3. 批量写入 FText 汉化
.\tools\uasset_tool\bin\Release\net10.0\uasset_tool.exe patch-batch `
    .\legacy_ue56\LustNLead\Content `
    .\data\patch_plan_all.json `
    .\mod_chs_ue56\LustNLead\Content

# 4. 重定向游戏字体至引擎自带 DroidSansFallback
.\tools\font_redirect_tool\bin\Release\net10.0\font_redirect_tool.exe redirect-to-droid `
    .\legacy_ue56\LustNLead\Content\Textures\UI\Font\BebasNeue-Regular_Font.uasset `
    .\mod_chs_ue56\LustNLead\Content\Textures\UI\Font\BebasNeue-Regular_Font.uasset

.\tools\font_redirect_tool\bin\Release\net10.0\font_redirect_tool.exe redirect-to-droid `
    .\legacy_ue56\LustNLead\Content\Textures\UI\Font\BarlowCondensed-Light_Font.uasset `
    .\mod_chs_ue56\LustNLead\Content\Textures\UI\Font\BarlowCondensed-Light_Font.uasset

# 5. 修补蓝图 Kismet 字节码中的 EX_TextConst 文本
python .\scripts\patch_kismet_textconst.py `
    .\legacy_ue56\LustNLead\Content `
    .\mod_chs_ue56\LustNLead\Content

# 6. 打包为 UE 5.6 Zen IoStore 补丁（_99_CHS_P）
retoc to-zen --version UE5_6 .\mod_chs_ue56 .\out\LustNLead-Windows_99_CHS_P.utoc
```

## 赞助
这是我的爱发电 https://afdian.com/a/mimangxiaoye | https://www.patreon.com/c/mimangxiaoye/membership 请我喝杯咖啡。当然，这并非强制，你完全可以不赞助。

## 更新日志

### 0.0.3
- 补全全部过场剧情字幕与角色语音字幕汉化：覆盖 `Animations/` 和 `Audio/` 下 442 个资产、共 544 条 `FText` 字幕（含 `Intro_Saloon`、`Graveyard_Enter/Exit`、`Intro_RebRup`、`Bandit`、`Intro_ShadowQueen` 过场剧情语音，以及 `Rebby`、`Molly`、`VampireQueen` 局内语音字幕，并同步打包 438 个 `.ubulk` 音频伴生文件）。
- 补全交互对话 `Data/Dialogue/DS_Rebby_Saloon` 中遗漏的 `"Never mind."` -> `"算了，没事。"`。
- 保留 `0.0.2` 的全部汉化、首页专属署名（仅在 `BPW_MenuVersion` 显示，局内右下角 `BPW_VersionNumber` 不加署名）、字体重定向与蓝图 Kismet 文本修复。

### 0.0.2
- 首页主菜单版本栏（`BPW_MenuVersion`）末尾添加署名：`社区中文翻译补丁 by 迷茫小业 制作`（仅在首页显示）。
- 局内右下角版本号（`BPW_VersionNumber`）保持原有汉化文本显示，不添加上述署名后缀。

### 0.0.1
- 首次发布，适配 UE 5.6。
- 修复主菜单与公告缺失中文字体的问题（IoStore 字体资产重定向至 `DroidSansFallback`）。
- 补全武器轮盘（`Fists` -> `拳头`）及门锁/解锁（`Unlocked` -> `已解锁` / `Locked` -> `已锁定`）、商店交易、波次提示等蓝图字节码文本汉化。
- 开源全部汉化脚本、工具源码与译文映射表，新增 MIT 许可证与构建说明。

## 开源与版权声明

1. 本仓库内由作者编写的工具源码、Python 脚本、译文映射 JSON 及文档遵循 **MIT License** 开源，欢迎自由学习、修改、二次创作与提交 PR。
2. 本仓库**不包含**任何《Lust & Lead》原版游戏本体、贴图、模型、音频、字体二进制文件或受版权保护的 `.pak` / `.ucas` / `.utoc` 原版资源。
3. 《Lust & Lead》及相关商标、美术与游戏内容版权均归原作者所有；本汉化补丁仅为非商业性质的爱好者本地化研究与交流作品，请支持正版游戏。
4. 译文由 AI 模型（`gemini4h`、`gemini4he`）辅助翻译并经本地测试封装，如有漏译或表述不当欢迎通过 Issue 反馈。
