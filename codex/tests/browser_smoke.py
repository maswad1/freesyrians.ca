"""Test the public artifact over HTTP with desktop and mobile Chromium."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from shutil import which
from threading import Thread
from urllib.request import urlopen

from playwright.sync_api import expect, sync_playwright

DIST = Path(__file__).resolve().parents[1] / "dist"


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass


def check_browser(origin, routes):
    chromium = which("chromium") or which("google-chrome")
    if not chromium:
        raise RuntimeError("Install Chromium or Google Chrome")
    errors = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=chromium)
        for width in (390, 1280):
            page = browser.new_page(viewport={"width": width, "height": 900})
            page.route("**/*", lambda route: route.continue_()
                       if route.request.url.startswith(origin + "/") else route.abort())
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.on("response", lambda response: errors.append(response.url)
                    if response.url.startswith(origin + "/") and response.status >= 400 else None)
            for path in routes:
                response = page.goto(origin + path)
                assert response and response.ok, path
                assert page.title().strip(), path
                html = page.locator("html")
                if html.get_attribute("lang") == "ar":
                    assert html.evaluate("(el) => getComputedStyle(el).direction") == "rtl", path

            for homepage, language, destination in (
                ("/", "en", "/index-ar.html"),
                ("/index-ar.html", "ar", "/index.html"),
            ):
                page.goto(origin + homepage)
                expect(page.locator("html")).to_have_attribute("lang", language)
                toggle = page.locator(".menu-toggle")
                link = page.locator(f'#mobile-navigation a[href="{destination[1:]}"]').first
                if width == 390:
                    expect(toggle).to_have_accessible_name(
                        "Open navigation menu" if language == "en" else "فتح قائمة التنقل"
                    )
                    toggle.focus()
                    page.keyboard.press("Enter")
                    expect(toggle).to_have_attribute("aria-expanded", "true")
                    page.keyboard.press("Escape")
                    expect(toggle).to_have_attribute("aria-expanded", "false")
                    toggle.click()
                else:
                    expect(toggle).to_be_hidden()
                link.click()
                expect(page).to_have_url(origin + destination)

            for path in ("/events/2026-liberation/", "/events/2026-liberation/index-en.html"):
                page.goto(origin + path)
                expect(page.locator('a[href*="docs.google.com/forms"]').first).to_be_visible()
                expect(page.locator('img[src*="free-syrians-google-form-qr.svg"]')).to_be_visible()
            page.close()
        browser.close()
    assert not errors, errors


def main():
    files = sorted(path for path in DIST.rglob("*") if path.is_file())
    assert DIST.joinpath("index.html").is_file()
    routes = {"/" + path.relative_to(DIST).as_posix() for path in files if path.suffix == ".html"}
    routes.update(path.removesuffix("index.html") for path in list(routes) if path.endswith("/index.html"))

    handler = partial(QuietHandler, directory=str(DIST))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        origin = f"http://127.0.0.1:{server.server_port}"
        try:
            for path in files:
                with urlopen(origin + "/" + path.relative_to(DIST).as_posix(), timeout=10) as response:
                    assert response.read() == path.read_bytes(), path
            check_browser(origin, sorted(routes))
        finally:
            server.shutdown()
            thread.join()
    print(f"Checked {len(files)} artifact files and {len(routes)} browser routes at desktop and mobile widths")


if __name__ == "__main__":
    main()
