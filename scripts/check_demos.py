#!/usr/bin/env python3
"""CI check: every demo must load clean, carry disclaimer/noindex/canonical/contact-CTA,
and every visible button must click without a JS error. Screenshots heroes."""
import functools, http.server, pathlib, re, sys, threading
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHOTS = ROOT / "screenshots"
DISCLAIMER = "Concept sample, not a client site. Preview prepared by Thomas Govens."

def main():
    demos = sorted(p.parent.name for p in ROOT.glob("*/index.html"))
    if not demos:
        print("FAIL: no demos found"); return 1
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    SHOTS.mkdir(exist_ok=True)
    failures = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for slug in demos:
            html = (ROOT / slug / "index.html").read_text(errors="replace")
            for label, pat in [
                ("disclaimer", re.escape(DISCLAIMER)),
                ("noindex", r'name="robots"[^>]*noindex'),
                ("canonical", rf'rel="canonical"[^>]*client-demos/{re.escape(slug)}/'),
                # Contact CTA: tap-to-call, or Messenger/Facebook booking link
                # for demos where the person declined a public phone number
                # (e.g. glory-glassforge).
                ("contact-cta", r'href="(?:tel:\+?[\d\-() ]+|https://(?:www\.)?facebook\.com/[^"]+)"'),
            ]:
                if not re.search(pat, html, re.I):
                    failures.append(f"{slug}: missing {label}")
            page = browser.new_page(viewport={"width": 390, "height": 844})
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" and "Failed to load resource" not in m.text else None)
            page.goto(f"http://127.0.0.1:{port}/{slug}/", wait_until="load")
            page.wait_for_timeout(400)
            page.screenshot(path=str(SHOTS / f"{slug}.png"))
            clicked = 0
            for i, btn in enumerate(page.query_selector_all("button")):
                try:
                    if not btn.is_visible():
                        continue
                    btn.click(timeout=2000); clicked += 1
                    page.wait_for_timeout(80)
                except Exception as e:
                    failures.append(f"{slug}: button {i} unclickable: {e.__class__.__name__}")
            # details/summary accordions
            for i in range(page.locator("summary:visible").count()):
                try: page.locator("summary:visible").nth(i).click(timeout=2000)
                except Exception: pass
            if errors:
                failures.append(f"{slug}: JS errors: {errors[:3]}")
            print(f"{slug}: buttons={clicked} js_errors={len(errors)}")
            page.close()
        browser.close()
    server.shutdown()
    if failures:
        print("\nFAIL\n" + "\n".join(failures)); return 1
    print(f"\nPASS: {len(demos)} demos"); return 0

if __name__ == "__main__":
    sys.exit(main())
