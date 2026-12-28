<p align="center"><img src="logo.png" width="80" height="80" alt="GitSkiff"></p>

# GitSkiff · 官方下载

GitSkiff 是一款使用 Rust 和 GPUI 构建的桌面 Git 客户端。通过提交图追踪分支和合并历史，在工作空间中管理多个仓库，也可以直接查看文件差异、按行暂存和提交。

**[查看发布版本与下载](https://github.com/EvilVarmilo/GitSkiff-Releases/releases)**　·　[报告问题](https://github.com/EvilVarmilo/GitSkiff-Releases/issues/new)

## Windows x64

请先安装 [Git for Windows](https://git-scm.com/downloads/win)。在 Releases 页面选择版本，展开 **Assets**，按使用方式选择一份软件包。如果列表为空，说明首个版本尚未发布。

| 文件 | 使用方式 |
| --- | --- |
| `*-windows-x64-setup.exe` | 为当前用户安装。默认添加「通过 GitSkiff 打开」右键菜单，可在安装时取消。 |
| `*-windows-x64-portable.zip` | 解压到单独目录后运行 `GitSkiff.exe`，不会注册右键菜单。 |
| `SHA256SUMS.txt` | 用于核对上面两个文件的 SHA-256。 |

安装版和便携版共用当前用户的设置。GitHub 自动生成的 **Source code** 压缩包仅包含本下载仓库的文件，不能用于安装 GitSkiff。

在下载目录打开 PowerShell，运行以下命令，将输出与同一版本的 `SHA256SUMS.txt` 逐项比对。

```powershell
Get-FileHash -Algorithm SHA256 .\GitSkiff-*-windows-x64-*
```

## 使用与反馈

GitSkiff 是闭源免费软件，允许个人和组织免费使用，包括商业工作。完整条款、品牌声明和第三方许可随软件包提供。未经授权，请勿将 GitSkiff 标志用作其他产品的品牌标识。

提交问题时请附上 GitSkiff 版本、Windows 版本、重现步骤及预期结果。这里的 Issues 公开可见，请先从截图和日志中移除令牌、仓库地址、个人路径和敏感代码。
