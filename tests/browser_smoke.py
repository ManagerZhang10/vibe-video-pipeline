"""可选。需 Playwright Chromium。只用临时作品验证网页提交、刷新、回执和跨工序增量。"""
import json
import struct
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "studio"))
import studio


def check(page, url):
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.goto(url)
    page.click("#new")
    page.fill('input[name="title"]', "试片")
    page.fill('textarea[name="direction"]', "为什么会有回声")
    page.click("#confirmCreate")
    page.wait_for_selector(".step")
    assert page.locator(".tab").all_text_contents() == [
        "01收集素材", "02写文案", "03定风格", "04分镜", "05动效", "06封面", "07渲染"
    ]
    for key in ["mat", "sty", "sb", "mv", "cover", "pub", "doc"]:
        page.click(f'.tab[data-k="{key}"]')
        assert page.locator(".step strong").inner_text() in page.locator(".tab.on").inner_text()
    page.fill("#draftText", "试着拍一下手。")
    page.fill("#stageNote", "补上时间差")
    page.click("#send")
    page.wait_for_selector("#receipt:not([hidden])")
    folder = studio.ROOT / "试片"
    msg, = (folder / "pages/inbox").glob("*.json")
    obj = json.loads(msg.read_text("utf-8"))
    assert obj["target"] == "gpt-6.3-astra" and obj["notes"]["doc"] == "补上时间差"
    cmd = [sys.executable, str(studio.SCRIPTS / "vk"), "inbox", str(folder), "--id", msg.stem]
    subprocess.check_output(cmd)
    subprocess.check_output(cmd + ["--reply", "已经核对"])
    page.reload()
    page.wait_for_function("document.querySelector('#reply').textContent.includes('已经核对')")
    assert page.input_value("#draftText") == "试着拍一下手。"
    page.click('.tab[data-k="sty"]')
    page.fill("#stageNote", "用白底")
    page.click("#send")
    page.wait_for_function("document.querySelector('#reply').textContent.includes('已入箱')")
    second, = (folder / "pages/inbox").glob("*.json")
    change = json.loads(second.read_text("utf-8"))
    assert change["notes"] == {"sty": "用白底"} and "proposed_script" not in change
    assert not errors, errors


def check_summary(page, url):
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.goto(url)
    page.click('.tab[data-k="cover"]')
    page.click("#summaryPanel summary")
    frame = page.frame_locator("#summaryPanel iframe")
    assert frame.locator("#title").input_value() == "试片"
    raw = ("WEBVTT\n\n00:00.000 --> 00:02.000\n先拍手。\n\n"
           "00:04.000 --> 00:09.100\n因为声音传播需要时间，所以能听到回声。")
    frame.locator("#file").set_input_files(dict(name="回声.vtt", mimeType="text/vtt", buffer=raw.encode()))
    frame.locator("#source").filter(has_text="回声.vtt").wait_for()
    assert "传播需要时间" in frame.locator("#lead").input_value()
    assert frame.locator('[data-key="time"]').input_value() == "00:00"
    assert frame.locator('[data-key="highlight"]').input_value() == "先拍手。"
    assert frame.locator("#question").input_value() == ""
    frame.locator("#lead").fill("声音被墙反射后回到耳朵。")
    frame.locator('[data-key="title"]').fill("声音走了一个来回")
    frame.locator('[data-key="highlight"]').fill("路程要算往返。")
    frame.locator('[data-key="body"]').fill("先走到墙面。\n再从墙面返回。")
    frame.locator('[data-key="flow"]').fill("发声 / 反射 / 听见")
    frame.locator('[data-key="time"]').fill("00:59")
    frame.locator("#status.bad").wait_for()
    assert frame.locator("#png").is_disabled()
    frame.locator('[data-key="time"]').fill("00:01")
    with page.expect_download() as saved:
        frame.locator("#save").click()
    draft = json.loads(saved.value.path().read_bytes())
    assert draft["items"][0]["time"] == "00:01" and draft["lead"].startswith("声音")
    assert draft["items"][0]["highlight"] == "路程要算往返。"
    page.reload()
    page.click("#summaryPanel summary")
    assert frame.locator("#lead").input_value() == draft["lead"]
    assert frame.locator('[data-key="highlight"]').input_value() == draft["items"][0]["highlight"]
    frame.locator("#add").click()
    frame.locator('[data-key="title"]').last.fill("没有时间的补充")
    frame.locator('[data-key="body"]').last.fill("墙越远，往返越久。")
    frame.locator('[data-act="up"]').last.click()
    frame.locator("#png:enabled").wait_for()
    assert frame.locator('[data-key="time"]').evaluate_all("rows=>rows.map(e=>e.value)") == ["","00:01"]
    assert frame.locator('[data-key="highlight"]').last.input_value() == "路程要算往返。"
    # Inspect the actual canvas draw order and ensure timestamps follow the selected chapter.
    labels = frame.locator("#paper").evaluate("""canvas => {
        const ctx=canvas.getContext("2d"), original=ctx.fillText, lines=[];
        ctx.fillText=function(text,...args){lines.push(text);original.call(this,text,...args)};
        try {layout(true);} finally {ctx.fillText=original;}
        return lines;
    }""")
    assert labels.index("摘要") < labels.index("核心观点") < labels.index("章节")
    assert labels.count("00:01") == 2 and "00:00" not in labels
    assert labels.index("1") < labels.index("没有时间的补充") < labels.index("2") < labels.index("声音走了一个来回")
    assert "先走到墙面。" in labels and "再从墙面返回。" in labels
    with page.expect_download() as image:
        frame.locator("#png").click()
    png = image.value.path().read_bytes()
    assert png.startswith(b"\x89PNG") and struct.unpack(">I", png[16:20])[0] == 1080
    # An explicit manuscript heading can be reused. Camera directions in timing
    # metadata must never become chapter titles or appear in the exported note.
    extracted = frame.locator("#paper").evaluate("""() => {
        const lines = ["拍手发声。","墙会反射声音。","因为声音往返需要时间，所以会听到回声。"]
            .map(text => ({scene:1,text}));
        const from = (name,chapters) => normalize(extract({lines,scenes:[{id:1,name}],chapters},{title:"回声"}));
        return [from("镜头推近",false),from("声音的往返",true)];
    }""")
    automatic, manuscript = extracted
    assert "镜头推近" not in json.dumps(automatic, ensure_ascii=False)
    assert len(automatic["items"][0]["body"].splitlines()) == 2
    assert manuscript["items"][0]["title"] == "声音的往返"
    assert manuscript["items"][0]["time"] == ""
    assert manuscript["items"][0]["highlight"] and not manuscript["question"]
    assert not (studio.ROOT / "试片/发布物料").exists()
    assert not errors, errors


def main():
    with tempfile.TemporaryDirectory() as work:
        studio.ROOT = Path(work).resolve()
        with studio.ThreadingHTTPServer(("127.0.0.1", 0), studio.H) as server:
            threading.Thread(target=server.serve_forever, daemon=True).start()
            try:
                with sync_playwright() as pw:
                    browser = pw.chromium.launch(headless=True)
                    try:
                        url = f"http://127.0.0.1:{server.server_port}"
                        check(browser.new_page(), url)
                        check_summary(browser.new_page(), url)
                        print("省流笔记导入、编辑、越界检查、草稿恢复和图片下载通过")
                    finally:
                        browser.close()
            finally:
                server.shutdown()
    print("七步、草稿、收件箱、回执和增量提交通过")


if __name__ == "__main__":
    main()
