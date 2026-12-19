"""省流长图和置顶评论。工作台与单文件编辑器共用模板，只在 CLI 显式导出时启动浏览器。"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import sys

import artifacts
from sync import parse_script_md

TEMPLATE = Path(__file__).resolve().parents[1] / "templates/summary.html"
DRAFT = "发布物料/省流笔记.json"


def local(root, path):
    if not path.resolve().is_relative_to(root):
        raise ValueError("省流素材须在作品目录内")
    return path


def read(root, path):
    if local(root, path).stat().st_size > 12_000_000:
        raise ValueError("源文件超过 12 MB，请精简字幕或压缩配图")
    return path.read_text("utf-8-sig")


def object_file(root, path):
    data = json.loads(read(root, path))
    if not isinstance(data, dict):
        raise ValueError(f"{path.name} 须为 JSON 对象")
    return data


def source_for(root):
    draft = root / DRAFT
    if draft.is_file():
        return draft
    timing = root / "materials/timing.json"
    if timing.is_file() and object_file(root, timing).get("lines"):
        return timing
    for ext in (".srt", ".vtt"):
        files = list(artifacts.files(root, (".", "配音与字幕", "deliver", "materials"), {ext}))
        if len(files) == 1:
            return files[0]
        if files:
            raise ValueError("有多份字幕，请用 --source 指定一份，或在编辑器中导入")
    script = root / "script.md"
    return script if script.is_file() else None


def payload(project, source=None, *, allow_empty=False):
    root = project.resolve()
    if not root.is_dir():
        raise ValueError("找不到作品目录")
    config = root / "series.json"
    series = object_file(root, config) if config.is_file() else {}
    author = str(series.get("handle") or "").strip()
    caption = artifacts.caption(root)
    title = read(root, caption).strip().split("\n")[0].lstrip("# ") if caption else ""
    result = dict(title=title or root.name, author="" if author == "@your_handle" else author,
                  project=hashlib.sha256(os.fsencode(root)).hexdigest()[:20])
    try:
        path = local(root, root / source) if source else source_for(root)
    except ValueError as exc:
        if not allow_empty:
            raise
        path = None
        result["warning"] = str(exc)
    if not path:
        if not allow_empty:
            raise ValueError("没有可用的时间轴、字幕、script.md 或省流笔记.json")
        return result
    result["name"] = path.name
    ext = path.suffix.lower()
    if ext == ".json":
        obj = object_file(root, path)
        if "items" in obj:
            if not isinstance(obj["items"], list):
                raise ValueError("省流笔记中的 items 须为数组")
            result["draft"] = obj
        else:
            # 不把分镜备注、配音设置等私有字段打包到离线编辑器。
            lines = obj.get("lines")
            if not isinstance(lines, list) or not lines:
                raise ValueError("时间轴没有口播，请换一份字幕或先写稿")
            result["timing"] = {
                "total": obj.get("total"),
                "lines": [{k: line.get(k) for k in ("scene", "text", "t", "end")} for line in lines],
                "scenes": [{k: sc.get(k) for k in ("id", "name", "t0")} for sc in obj.get("scenes", [])],
            }
    elif ext in (".srt", ".vtt"):
        result["subtitles"] = read(root, path)
    elif ext == ".md":
        script = parse_script_md(read(root, path))
        if script["title"] and not title:
            result["title"] = script["title"]
        sections = script["scenes"] or [dict(name="", lines=[dict(text=t) for t in script["intro"]])]
        lines = [dict(scene=i, text=ln["text"]) for i, sc in enumerate(sections) for ln in sc["lines"]]
        result["timing"] = dict(lines=lines, chapters=bool(script["scenes"]),
                                scenes=[dict(id=i, name=sc["name"]) for i, sc in enumerate(sections)])
    else:
        raise ValueError("输入须为时间轴、SRT、VTT、口播稿 MD 或省流笔记 JSON")
    if not result.get("draft") and series.get("avatar"):
        avatar = local(root, root / series["avatar"])
        kind = {".png": "png", ".jpg": "jpeg", ".jpeg": "jpeg", ".webp": "webp"}.get(avatar.suffix.lower())
        if kind and avatar.is_file() and avatar.stat().st_size <= 500_000:
            result["avatar"] = "data:image/" + kind + ";base64," + base64.b64encode(avatar.read_bytes()).decode()
    return result


def editor(data):
    version = hashlib.sha256(json.dumps(data, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:20]
    data = dict(data, version=version)
    encoded = json.dumps(data, ensure_ascii=False, allow_nan=False).replace("<", r"\u003c")
    return TEMPLATE.read_text("utf-8").replace("<!--SOURCE-->", encoded)


def export(page):
    try:
        from playwright.sync_api import Error as BrowserError, sync_playwright
    except ImportError:
        raise ValueError("命令行出图需要 Python Playwright 和 Chromium。也可直接打开编辑器下载。") from None
    with sync_playwright() as pw:
        try:
            browser = pw.chromium.launch(headless=True)
        except BrowserError:
            raise ValueError("无法启动 Chromium。请检查 Playwright 浏览器，或在编辑器中点击下载长图。") from None
        try:
            tab = browser.new_page(offline=True)
            tab.goto(page.as_uri(), timeout=15000)
            result = tab.evaluate("() => window.exportNote()")
        except BrowserError as exc:
            raise ValueError(f"检查编辑器时出错：{exc}") from None
        finally:
            browser.close()
    if result.get("error"):
        raise ValueError(result["error"])
    return base64.b64decode(result["png"]), result["comment"]


def main():
    ap = argparse.ArgumentParser(description="生成可独立使用的评论区省流编辑器。离线摘录，支持作者精写稿。")
    ap.add_argument("project", nargs="?", default=".", type=Path)
    ap.add_argument("--source", help="项目内的相对路径，支持 SRT、VTT、timing.json、script.md、笔记 JSON")
    ap.add_argument("--export", action="store_true", help="另存 1080 像素宽的 PNG 和置顶评论 TXT，需要 Playwright")
    ap.add_argument("-o", "--out", type=Path, help="输出目录，默认是作品下的发布物料")
    args = ap.parse_args()
    try:
        data = payload(args.project, args.source)
        folder = (args.out or local(args.project.resolve(), args.project / "发布物料")).resolve()
        folder.mkdir(parents=True, exist_ok=True)
        page, image, copy = (folder / f for f in ("省流编辑器.html", "评论区省流.png", "置顶评论.txt"))
        if any(f.is_symlink() for f in (page, image, copy)):
            raise ValueError("输出文件不能是符号链接")
        page.write_text(editor(data), "utf-8")
        print("来自", data["name"], "·", "作者稿" if "draft" in data else "离线摘录，请核对文意和时间")
        print(page)
        if args.export:
            png, comment = export(page)
            image.write_bytes(png)
            copy.write_text(comment + "\n", "utf-8")
            print(image, copy, sep="\n")
    except (OSError, ValueError, AttributeError, TypeError, KeyError) as exc:
        sys.exit(f"无法生成省流笔记：{exc}")


if __name__ == "__main__":
    main()
