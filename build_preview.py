"""Render the site locally the way GitHub Pages (Jekyll) will, for previewing.
Usage: python3 build_preview.py  ->  writes _preview/index.html"""
import pathlib, re, shutil, yaml, datetime
from liquid import parse
root = pathlib.Path(__file__).parent
cfg = yaml.safe_load((root / "_config.yml").read_text())
data = {p.stem: yaml.safe_load(p.read_text()) for p in (root / "_data").glob("*.yml")}
for n in data.get("news", []):
    if isinstance(n["date"], datetime.date): n["date"] = datetime.datetime.combine(n["date"], datetime.time())
src = re.sub(r"\A---\n.*?---\n", "", (root / "index.html").read_text(), flags=re.S)
html = parse(src).render({"site": {**cfg, "data": data}})
out = root / "_preview"; shutil.rmtree(out, ignore_errors=True)
shutil.copytree(root / "assets", out / "assets"); (out / "index.html").write_text(html)
print("wrote", out / "index.html", len(html))
