"""Download the user-supplied UI Bowl screenshots for offline reference."""

import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent
URLS = json.loads((ROOT / "references.json").read_text(encoding="utf-8"))["images"]
IMAGES = ROOT / "images"
IMAGES.mkdir(exist_ok=True)


def download(entry):
    index, url = entry
    target = IMAGES / f"{index:03}.png"
    if target.exists() and target.stat().st_size > 0:
        return index, None
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(request, timeout=30) as source:
            content = source.read()
        if not content.startswith(b"\x89PNG\r\n\x1a\n"):
            raise ValueError("response is not a PNG")
        target.write_bytes(content)
        return index, None
    except Exception as exc:
        return index, str(exc)


with ThreadPoolExecutor(max_workers=6) as pool:
    results = [future.result() for future in as_completed(pool.submit(download, item) for item in enumerate(URLS, 1))]

failures = sorted((index, error) for index, error in results if error)
print(f"Archived {len(URLS) - len(failures)}/{len(URLS)} images")
for index, error in failures:
    print(f"{index:03}: {error}")
if failures:
    raise SystemExit(1)
