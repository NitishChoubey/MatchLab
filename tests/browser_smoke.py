"""Optional: install playwright==1.52.0 and Chrome, then run python tests/browser_smoke.py."""
import os
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

with socket.socket() as sock:
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]

with tempfile.TemporaryDirectory() as tmp:
    process = subprocess.Popen([sys.executable, "-m", "uvicorn", "app:app", "--port", str(port)],
                               env=dict(os.environ, MATCHLAB_DB=str(Path(tmp)/"test.sqlite")))
    try:
        for _ in range(100):
            try:
                socket.create_connection(("127.0.0.1",port), timeout=1).close()
                break
            except OSError:
                time.sleep(.2)
        with sync_playwright() as p:
            browser = p.chromium.launch(channel="chrome", headless=True)
            page = browser.new_page(viewport={"width":1360,"height":950})
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.goto(f"http://127.0.0.1:{port}")
            expect(page.locator("article.good")).to_have_count(5, timeout=120000)
            page.screenshot(path=".local/desktop.png")
            page.click("#bench")
            expect(page.locator("#evaluation details")).to_have_count(12)
            page.click("#search")
            page.fill("#exclude","Engineer, Developer, Designer, Analyst")
            page.click("#run")
            expect(page.get_by_text("No eligible roles.", exact=False)).to_be_visible()
            page.set_viewport_size({"width":390,"height":844})
            page.select_option("#scenario","1")
            expect(page.locator("article.good")).to_have_count(5)
            assert page.evaluate("document.body.scrollWidth <= innerWidth")
            assert errors == [], errors
            print("Browser smoke test passed")
            browser.close()
    finally:
        process.terminate()
        process.wait()
