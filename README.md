# Lust & Lead 简体中文汉化补丁

- **适用游戏版本**：`v0.0.1b` Alpha Supporter Build (Windows / Unreal Engine 5.6)
- **当前发布版本**：`0.0.1`
- **翻译方式**：使用 AI 进行翻译（翻译模型：`gemini4h` 和 `gemini4he`）

## 下载与安装说明

前往本仓库右侧 **[Releases](https://github.com/mimangxiaoye/LustNLead-CHS/releases)** 页面下载最新压缩包 `LustNLead_v0.0.1b_CHS_Patch.zip`。

**解压之后替换游戏文件就可以玩了。**

具体步骤：
1. 将压缩包解压到游戏根目录（即包含 `LustNLead` 文件夹和 `LustNLead.exe` 的目录）。
2. 如系统提示是否替换文件，选择替换即可。
3. 启动游戏即可体验中文版。

## 补丁内容

- 完整简体中文汉化（主菜单、公告、设置、HUD、武器轮盘、门锁/解锁提示、商店交易、教程、对话、任务与结算提示等）。
- 内置中文字体兼容重定向（重定向至引擎自带 `DroidSansFallback`，无需额外字体包）。
- 仅包含 3 个补丁文件（`LustNLead-Windows_99_CHS_P.pak` / `.ucas` / `.utoc`），不修改任何原版文件与游戏代码逻辑。

## 卸载方法

删除游戏目录 `LustNLead\Content\Paks\` 下的以下 3 个文件即可恢复原版英文：
- `LustNLead-Windows_99_CHS_P.pak`
- `LustNLead-Windows_99_CHS_P.ucas`
- `LustNLead-Windows_99_CHS_P.utoc`

## 更新日志

### 0.0.1
- 首次发布，适配 UE 5.6。
- 修复主菜单与公告缺失中文字体的问题（IoStore 字体资产重定向至 `DroidSansFallback`）。
- 补全武器轮盘（`Fists` -> `拳头`）及门锁/解锁（`Unlocked` -> `已解锁` / `Locked` -> `已锁定`）、交易、商店、波次、提示等蓝图字节码文本汉化。
