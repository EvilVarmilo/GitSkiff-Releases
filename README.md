<p align="center"><img src="logo.png" width="80" height="80" alt="GitSkiff"></p>

# GitSkiff · 官方下载

GitSkiff 是一款使用 Rust 和 GPUI 构建的桌面 Git 客户端。通过提交图追踪分支和合并历史，在工作空间中管理多个仓库，也可以直接查看文件差异、按行暂存和提交。

**[查看发布版本与下载](https://github.com/EvilVarmilo/GitSkiff-Releases/releases)**　·　[报告问题](https://github.com/EvilVarmilo/GitSkiff-Releases/issues/new)

## Windows x64

请先安装 [Git for Windows](https://git-scm.com/downloads/win)。在 Releases 页面选择版本，展开 **Assets**，选择需要的软件包。如果列表为空，说明首个版本尚未发布。

| 文件 | 使用方式 |
| --- | --- |
| `*-windows-x64-setup.exe` | 为当前用户安装。默认添加「通过 GitSkiff 打开」右键菜单，可在安装时取消。 |
| `*-windows-x64-portable.zip` | 解压到单独目录后运行 `GitSkiff.exe`，不会注册右键菜单。 |

安装版和便携版共用当前用户的设置。

## Linux

| 文件 | 架构 | 使用方式 |
| --- | --- | --- |
| `GitSkiff-linux-x86_64.tar.gz` | x64 | 解压后运行 `./GitSkiff/gitskiff`，可在命令后加仓库路径。 |
| `GitSkiff-linux-aarch64.tar.gz` | ARM64 | 解压后运行 `./GitSkiff/gitskiff`，可在命令后加仓库路径。 |

桌面需要 X11 或 Wayland、图形驱动和中文字体，系统目录选择使用 `xdg-desktop-portal` 及其桌面后端。Debian 12 可先安装以下依赖。

```bash
sudo apt install git libxcb1 libxkbcommon-x11-0 libfontconfig1 libvulkan1 \
  mesa-vulkan-drivers fonts-noto-cjk fonts-dejavu \
  xdg-desktop-portal xdg-desktop-portal-gtk
```

## macOS

| 文件 | 架构 | 使用方式 |
| --- | --- | --- |
| `GitSkiff-macos-arm64.zip` | Apple Silicon | 解压后打开 `GitSkiff.app`，也可从终端运行包内的 `Contents/MacOS/gitskiff`。 |
| `GitSkiff-macos-x86_64.zip` | Intel | 解压后打开 `GitSkiff.app`，也可从终端运行包内的 `Contents/MacOS/gitskiff`。 |

两个构建均使用本地临时签名，未做 Developer ID 签名或公证，首次打开时需在 Finder 中右键选择「打开」。界面快捷键可用 ⌘ 代替 Ctrl。

## 校验文件

`SHA256SUMS.txt` 列出同一版本六个软件包的 SHA-256。GitHub 自动生成的 **Source code** 压缩包仅包含本下载仓库的文件，不能用于安装 GitSkiff。

下载全部软件包后，在下载目录运行以下命令核对（Windows 在 PowerShell 中将输出与 `SHA256SUMS.txt` 逐项比对）：

```powershell
Get-FileHash -Algorithm SHA256 .\GitSkiff-*
```

```bash
sha256sum -c SHA256SUMS.txt
```

## 使用与反馈

GitSkiff 是闭源免费软件，允许个人和组织免费使用，包括商业工作。完整条款、品牌声明和第三方许可随软件包提供。未经授权，请勿将 GitSkiff 标志用作其他产品的品牌标识。

提交问题时请附上 GitSkiff 版本、操作系统版本、重现步骤及预期结果。这里的 Issues 公开可见，请先从截图和日志中移除令牌、仓库地址、个人路径和敏感代码。
