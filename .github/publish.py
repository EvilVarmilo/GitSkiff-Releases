"""Promote only the seven validated files from a temporary delivery branch."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import urllib.request

REPO = "EvilVarmilo/GitSkiff-Releases"


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def api(method, endpoint, data=None):
    upload = isinstance(data, bytes)
    host = "uploads.github.com" if upload else "api.github.com"
    url = f"https://{host}/repos/{REPO}/{endpoint}"
    payload = data if upload or data is None else json.dumps(data).encode()
    request = urllib.request.Request(url, payload, method=method, headers={
        "Authorization": "Bearer " + os.environ["GH_TOKEN"],
        "Accept": "application/vnd.github+json",
        "Content-Type": "application/octet-stream" if upload else "application/json",
        "User-Agent": "GitSkiff-Releases",
    })
    with urllib.request.urlopen(request, timeout=150) as response:
        return json.loads(response.read() or b"null")


def prepare(tag):
    if not re.fullmatch(r"v(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}", tag):
        raise ValueError("Expected vMAJOR.MINOR.PATCH")
    prefix = f"GitSkiff-{tag[1:]}-windows-x64"
    names = [prefix + "-setup.exe", prefix + "-portable.zip",
             "GitSkiff-linux-x86_64.tar.gz", "GitSkiff-linux-aarch64.tar.gz",
             "GitSkiff-macos-arm64.zip", "GitSkiff-macos-x86_64.zip", "SHA256SUMS.txt"]
    base = git("rev-parse", "HEAD^")
    changed = git("diff", "--name-only", base, "HEAD").splitlines()
    if sorted(changed) != sorted("packages/" + name for name in names):
        raise ValueError("Unexpected delivery changes")
    paths = [Path("packages", name) for name in names]
    if any(p.is_symlink() or not p.is_file() or not p.stat().st_size for p in paths):
        raise ValueError("Invalid package")
    hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    expected = sorted(f"{hashes[p.name]}  {p.name}" for p in paths[:-1])
    if sorted(paths[-1].read_text(encoding="ascii").splitlines()) != expected:
        raise ValueError("Package checksums do not match")
    return base, paths, hashes


def publish():
    branch = os.environ["GITHUB_REF_NAME"]
    tag = branch.removeprefix("incoming/")
    if branch != f"incoming/{tag}" or git("rev-parse", "HEAD") != os.environ["GITHUB_SHA"]:
        raise ValueError("Unexpected delivery ref")
    base, paths, hashes = prepare(tag)
    if api("GET", "git/ref/heads/main")["object"]["sha"] != base:
        raise ValueError("Delivery must be based on the current public main branch")
    tags = api("GET", f"git/matching-refs/tags/{tag}")
    if any(ref["ref"] == f"refs/tags/{tag}" for ref in tags):
        raise ValueError("A public tag already exists. Never replace a released version.")
    notes = """## Windows x64

请先安装 [Git for Windows](https://git-scm.com/downloads/win)，然后选择下面的一种下载方式。

- **安装版**　运行 `*-windows-x64-setup.exe`，可选择添加「通过 GitSkiff 打开」右键菜单。
- **便携版**　解压 `*-windows-x64-portable.zip` 后运行 `GitSkiff.exe`，不会注册右键菜单。

## Linux

- **x64**　解压 `GitSkiff-linux-x86_64.tar.gz` 后运行 `./GitSkiff/gitskiff`。
- **ARM64**　解压 `GitSkiff-linux-aarch64.tar.gz` 后运行 `./GitSkiff/gitskiff`。

桌面需要 X11 或 Wayland、图形驱动和中文字体，系统目录选择使用 `xdg-desktop-portal` 及其桌面后端。依赖与 Debian 12 的安装命令见[下载页](https://github.com/EvilVarmilo/GitSkiff-Releases#linux)。

## macOS

- **Apple Silicon（arm64）**　解压 `GitSkiff-macos-arm64.zip` 后打开 `GitSkiff.app`。
- **Intel（x86_64）**　解压 `GitSkiff-macos-x86_64.zip` 后打开 `GitSkiff.app`。

也可从终端运行包内的 `Contents/MacOS/gitskiff`。两个 macOS 构建都只使用本地临时签名，未做 Developer ID 签名或公证，首次打开时需在 Finder 中右键选择「打开」。

- **校验文件**　`SHA256SUMS.txt` 包含上述六个软件包的 SHA-256。

GitHub 自动生成的 Source code 压缩包只包含下载页和发布脚本。"""
    draft = api("POST", "releases", {
        "tag_name": tag, "target_commitish": base, "name": f"GitSkiff {tag}",
        "draft": True, "body": notes,
    })
    release = f"releases/{draft['id']}"
    for path in paths:
        uploaded = api("POST", f"{release}/assets?name={path.name}", path.read_bytes())
        if (uploaded["state"] != "uploaded" or uploaded["name"] != path.name
                or uploaded["digest"] != "sha256:" + hashes[path.name]):
            raise ValueError("Upload verification failed. The release is still a draft.")
    result = api("PATCH", release, {"draft": False})
    print(result["html_url"])
    ref = f"heads/{branch}"
    if api("GET", f"git/ref/{ref}")["object"]["sha"] == os.environ["GITHUB_SHA"]:
        api("DELETE", f"git/refs/{ref}")


if __name__ == "__main__":
    publish()
