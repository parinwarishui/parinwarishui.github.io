"""
app.py: the Flask app behind the site.

It reads Markdown files from content/ and turns them into pages.

    python app.py      -> run the site locally at http://127.0.0.1:8001
    python freeze.py   -> build the static site into build/ (what gets deployed)
"""

import json
import os

import frontmatter  # reads the --- metadata block at the top of a .md file
import markdown  # turns Markdown text into HTML
from flask import Flask, abort, render_template

app = Flask(__name__)


# ---------------------------------------------------------------------------
# 1. Settings you might want to change
# ---------------------------------------------------------------------------

# Where the Markdown files live
POSTS_DIR = "content/posts"
PROJECTS_DIR = "content/projects"

# Your details, shown in the sidebar, home page and contact links
SITE = {
    "name": "Parinwaris (Hui) Pangprasertgul",
    "title": "Computer Science & Design · SUTD",
    "bio": "Passionate in backend engineering, data systems, data science and smart cities.",
    "email": "parinwaris.pangprasertgul@gmail.com",
    "github": "https://github.com/parinwarishui",
    "linkedin": "https://linkedin.com/in/parinwaris-pangprasertgul",
    "photo": "/static/img/parinwaris.jpg",
}

# The links in the top nav bar: (label, url)
NAV_LINKS = [
    ("Home", "/"),
    ("Projects", "/projects/"),
    ("Blog", "/blog/"),
    ("CV", "/cv/"),
    ("Search", "/search/"),
]

# The arts site is still in development, so its nav tab is hidden for now.
# When it is ready, set SHOW_ARTS_TAB = True and rebuild. That's all.
SHOW_ARTS_TAB = False
ARTS_SITE_URL = "https://parinwarishui.github.io/arts-site/"


@app.context_processor
def shared_template_values():
    """Make these values available in every template automatically."""
    return {
        "site": SITE,
        "nav_links": NAV_LINKS,
        "show_arts_tab": SHOW_ARTS_TAB,
        "arts_site_url": ARTS_SITE_URL,
    }


# ---------------------------------------------------------------------------
# 2. Reading the Markdown content
# ---------------------------------------------------------------------------

def render_md(text):
    """Turn Markdown text into HTML.

    Extensions:
      fenced_code  ``` code blocks
      tables       | col | col | tables
      attr_list    {.class} on elements
      nl2br        a single line break becomes <br>
    """
    return markdown.markdown(
        text, extensions=["fenced_code", "tables", "attr_list", "nl2br"]
    )


def load_content(directory):
    """Read every .md file in a folder and return them newest-first.

    Files starting with "_" are skipped. Each item is a dict with:
    slug (filename without .md, used in the URL), title, date, tags,
    summary, image, and content (the body as HTML).
    """
    if not os.path.isdir(directory):
        return []

    items = []
    for filename in os.listdir(directory):
        if not filename.endswith(".md") or filename.startswith("_"):
            continue

        post = frontmatter.load(os.path.join(directory, filename))
        items.append({
            "slug": filename[:-len(".md")],
            "title": post.get("title", "Untitled"),
            "date": str(post.get("date", "")),
            "tags": post.get("tags", []),
            "summary": post.get("summary", ""),
            "image": post.get("image", None),
            "content": render_md(post.content),
        })

    items.sort(key=lambda item: item["date"], reverse=True)
    return items


def find_by_slug(directory, slug):
    """Return the one item in `directory` whose slug matches, or show a 404."""
    for item in load_content(directory):
        if item["slug"] == slug:
            return item
    abort(404)


# ---------------------------------------------------------------------------
# 3. Pages (each function below is one URL on the site)
# ---------------------------------------------------------------------------

@app.route("/")
def home():
    return render_template(
        "home.html",
        page="home",
        recent_projects=load_content(PROJECTS_DIR)[:5],
        recent_posts=load_content(POSTS_DIR)[:5],
    )


@app.route("/projects/")
def projects():
    return render_template(
        "projects.html", page="projects", projects=load_content(PROJECTS_DIR)
    )


@app.route("/projects/<slug>/")
def project(slug):
    return render_template(
        "project.html", page="projects", project=find_by_slug(PROJECTS_DIR, slug)
    )


@app.route("/blog/")
def blog():
    return render_template("blog.html", page="blog", posts=load_content(POSTS_DIR))


@app.route("/blog/<slug>/")
def post(slug):
    return render_template(
        "post.html", page="blog", post=find_by_slug(POSTS_DIR, slug)
    )


@app.route("/cv/")
def cv():
    return render_template("cv.html", page="cv")


@app.route("/search/")
def search():
    """Search page.

    GitHub Pages has no server, so we put a small JSON list of every post
    and project into the page, and JavaScript in search.html filters it.
    """
    index = []
    for kind, directory, url_prefix in [
        ("post", POSTS_DIR, "/blog/"),
        ("project", PROJECTS_DIR, "/projects/"),
    ]:
        for item in load_content(directory):
            index.append({
                "title": item["title"],
                "summary": item["summary"],
                "tags": item["tags"],
                "date": item["date"],
                "url": f"{url_prefix}{item['slug']}/",
                "type": kind,
            })

    return render_template("search.html", page="search", search_index=json.dumps(index))


# ---------------------------------------------------------------------------
# 4. Local dev server (only runs with `python app.py`)
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8001))
    print(f"Main site running at http://127.0.0.1:{port}")
    app.run(debug=True, port=port)
