from pathlib import Path
from shutil import copytree, rmtree
from jinja2 import Environment, FileSystemLoader, select_autoescape

base_dir = Path(__file__).resolve().parent
dist_dir = base_dir / "dist"

env = Environment(
    loader=FileSystemLoader(base_dir / "templates"),
    autoescape=select_autoescape(["html", "xml"])
)

template = env.get_template("base.html")

if dist_dir.exists():
    rmtree(dist_dir)

dist_dir.mkdir()

# Generate the html!
html = template.render()

(dist_dir / "index.html").write_text(
    html,
    encoding="utf-8"
)

# Copy static assets (images and css)
copytree(base_dir / "static", dist_dir / "static")

print("Website built successfully!")