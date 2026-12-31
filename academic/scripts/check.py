"""Check the production output against the configured project prefix."""
from html.parser import HTMLParser
from pathlib import Path
import tomllib
from urllib.parse import urljoin, urlsplit

base = tomllib.loads(Path("hugo.toml").read_text())["baseURL"]
root = Path("public")
errors = []


class Links(HTMLParser):
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key not in ("href", "src") or not value:
                continue
            url = urlsplit(urljoin(page_url, value))
            if url.netloc != urlsplit(base).netloc:
                continue
            prefix = urlsplit(base).path
            target = root / url.path.removeprefix(prefix)
            if target.is_dir():
                target /= "index.html"
            if not url.path.startswith(prefix) or not target.is_file():
                errors.append(f"{page}: broken link {value}")


pages = list(root.rglob("*.html"))
if not (root / "index.html").exists():
    raise SystemExit("Build the site first")
for page in pages:
    page_url = urljoin(base, page.relative_to(root).as_posix())
    Links().feed(page.read_text(encoding="utf-8"))
if errors:
    raise SystemExit("\n".join(errors))
print(f"Checked links on {len(pages)} pages")
