#!/usr/bin/env python3
"""CI check: every demo must load clean, carry disclaimer/noindex/canonical/contact-CTA,
link every social platform its copy mentions, and every visible button must click
without a JS error. Screenshots heroes.

Social rule (added after Cottage Sweets mentioned Facebook 5x, linked 0x):
if visible copy mentions Facebook/Instagram/TikTok, the page must contain a
real href to that platform. Schema sameAs alone does not count. A demo that
only name-drops a platform without an account to link (e.g. review
attribution for a business with no verified page) can opt out per platform
with an HTML comment: <!-- social-check: exempt facebook -->

Favicon rule (added Dec 26, 2026, after every demo tab showed the blank-page
default): every demo must carry a rel="icon" link to a real, non-empty file
in its own folder; SVG favicons must parse as XML. An empty/data: href
(e.g. href="data:,") does not count."""
import functools, http.server, pathlib, re, sys, threading
import xml.etree.ElementTree as ET
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHOTS = ROOT / "screenshots"
DISCLAIMER = "Concept sample, not a client site. Preview prepared by Thomas Govens."
SOCIALS = {"facebook": "facebook.com", "instagram": "instagram.com", "tiktok": "tiktok.com"}

def social_failures(slug, html):
    """Copy mentioning a platform must link it (the Cottage Sweets miss)."""
    exempt = {m.lower() for m in re.findall(r"social-check:\s*exempt\s+(\w+)", html, re.I)}
    text = re.sub(r"<(script|style)\b[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    out = []
    for name, domain in SOCIALS.items():
        if name in exempt:
            continue
        if re.search(rf"\b{name}\b", text, re.I) and not re.search(
            rf'href="https://(?:www\.)?{re.escape(domain)}/', html, re.I
        ):
            out.append(f"{slug}: copy mentions {name} but no {domain} link")
    return out

def favicon_failures(slug, html):
    """Every demo needs its own tab icon: rel=icon -> existing non-empty file."""
    m = re.search(r'<link[^>]*rel="icon"[^>]*>', html, re.I)
    if not m:
        return [f"{slug}: missing favicon (no rel=icon link)"]
    href = re.search(r'href="([^"]*)"', m.group(0), re.I)
    href = href.group(1).strip() if href else ""
    if not href or href.startswith(("data:", "http://", "https://", "//")):
        return [f"{slug}: favicon href is not a local file: {href!r}"]
    target = (ROOT / slug / href.split("?")[0].split("#")[0]).resolve()
    if ROOT.resolve() not in target.parents or not target.is_file() or target.stat().st_size == 0:
        return [f"{slug}: favicon file missing/empty: {href}"]
    if target.suffix.lower() == ".svg":
        try:
            ET.parse(target)
        except ET.ParseError as e:
            return [f"{slug}: favicon SVG does not parse: {e}"]
    return []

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
            patterns = [
                ("disclaimer", re.escape(DISCLAIMER)),
                ("noindex", r'name="robots"[^>]*noindex'),
                ("canonical", rf'rel="canonical"[^>]*client-demos/{re.escape(slug)}/'),
                # Contact CTA: tap-to-call, or Messenger/Facebook booking link
                # for demos where the person declined a public phone number
                # (e.g. glory-glassforge).
                ("contact-cta", r'href="(?:tel:\+?[\d\-() ]+|https://(?:www\.)?facebook\.com/[^"]+)"'),
            ]
            # Contact exemption: a concept for a business with no public
            # contact yet (unnamed, nothing verified to link) can opt out
            # with an HTML comment: <!-- contact-check: exempt ... -->
            # Inventing a phone/Facebook to satisfy this check is worse.
            if re.search(r"contact-check:\s*exempt", html, re.I):
                patterns = [p for p in patterns if p[0] != "contact-cta"]
            for label, pat in patterns:
                if not re.search(pat, html, re.I):
                    failures.append(f"{slug}: missing {label}")
            failures.extend(social_failures(slug, html))
            failures.extend(favicon_failures(slug, html))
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
