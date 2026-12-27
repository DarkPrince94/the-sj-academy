"""Smoke-test the built site at its real GitHub Pages project path.

Run after building with:
  SITE=https://darkprince94.github.io BASE_PATH=/the-sj-academy python build.py
Requires Playwright and Chromium.
"""
import os
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
SITE = os.environ.get("SITE", "https://darkprince94.github.io").rstrip("/")
BASE_PATH = os.environ.get("BASE_PATH", "/the-sj-academy").rstrip("/")
PORT = 8765

if not BASE_PATH.startswith("/") or BASE_PATH == "":
    raise SystemExit("BASE_PATH must be a non-empty path beginning with '/'.")

class PagesPathHandler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        clean = urlsplit(path).path
        if clean == BASE_PATH:
            clean = "/"
        elif clean.startswith(BASE_PATH + "/"):
            clean = clean[len(BASE_PATH):]
        return super().translate_path(clean)

    def log_message(self, *_args):
        pass

handler = partial(PagesPathHandler, directory=str(DIST))
server = ThreadingHTTPServer(("127.0.0.1", PORT), handler)
thread = threading.Thread(target=server.serve_forever, daemon=True)
thread.start()

base_url = f"http://127.0.0.1:{PORT}{BASE_PATH}"
pages = ["", "about", "academics", "skills-training", "admissions", "contact"]
checks = []

def check(label, passed, detail=""):
    checks.append((label, bool(passed), detail))
    print(f'{"PASS" if passed else "FAIL"}: {label}' + (f" — {detail}" if detail else ""))

try:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()
        failed_responses = []
        page.on("response", lambda response: failed_responses.append(
            f"{response.status} {response.url}"
        ) if response.status >= 400 else None)

        for language in ("en", "ur"):
            for slug in pages:
                route = f"/{language}/" + (f"{slug}/" if slug else "")
                response = page.goto(base_url + route, wait_until="networkidle")
                check(f"{language} {slug or 'home'} returns HTTP 200",
                      response is not None and response.status == 200,
                      "" if response is None else str(response.status))
                check(f"{language} {slug or 'home'} keeps the Pages prefix",
                      page.url.startswith(base_url + route), page.url)
                check(f"{language} {slug or 'home'} has exactly one H1",
                      page.locator("h1").count() == 1)
                check(f"{language} {slug or 'home'} has the correct document language",
                      page.locator("html").get_attribute("lang") == language)
                canonical = page.locator('link[rel="canonical"]').get_attribute("href")
                check(f"{language} {slug or 'home'} canonical URL includes Pages path",
                      canonical == f"{SITE}{BASE_PATH}{route}", str(canonical))
                css = page.locator('link[rel="stylesheet"]').first.get_attribute("href")
                check(f"{language} {slug or 'home'} stylesheet uses Pages path",
                      bool(css and css.startswith(BASE_PATH + "/assets/")), str(css))
                image_results = page.evaluate("""async () => {
                    const imgs = [...document.images];
                    imgs.forEach(img => { img.loading = "eager"; });
                    return await Promise.all(imgs.map(img =>
                        img.decode().then(() => ({src: img.src, ok: true}))
                            .catch(() => ({src: img.src, ok: false}))
                    ));
                }""")
                broken = [item["src"] for item in image_results if not item["ok"]]
                check(f"{language} {slug or 'home'} images load", not broken, str(broken[:2]))

        page.goto(base_url + "/en/admissions/", wait_until="networkidle")
        page.locator('.lg a[hreflang="ur"]').click()
        page.wait_for_url("**/the-sj-academy/ur/admissions/")
        check("Language switch preserves project path and current page",
              page.url.endswith("/the-sj-academy/ur/admissions/"), page.url)

        check("No failed browser requests", not failed_responses, str(failed_responses[:5]))
        context.close()
        browser.close()
finally:
    server.shutdown()
    server.server_close()

failed = [item for item in checks if not item[1]]
print(f"\nBase-path QA: {len(checks) - len(failed)} passed, {len(failed)} failed.")
if failed:
    raise SystemExit(1)
