"""
freeze.py: build the whole site as plain HTML files into build/.

    python freeze.py

GitHub Actions runs this on every push to main and publishes build/.
"""

from flask_frozen import Freezer

from app import POSTS_DIR, PROJECTS_DIR, app, load_content

app.config["FREEZER_DESTINATION"] = "build"
app.config["FREEZER_RELATIVE_URLS"] = True
freezer = Freezer(app)


# Frozen-Flask finds simple pages (/, /blog/, /cv/ ...) by itself.
# Pages with a <slug> need a list of slugs, given by the functions below.
# Each function name must match the route function in app.py.

@freezer.register_generator
def post():
    for item in load_content(POSTS_DIR):
        yield {"slug": item["slug"]}


@freezer.register_generator
def project():
    for item in load_content(PROJECTS_DIR):
        yield {"slug": item["slug"]}


if __name__ == "__main__":
    freezer.freeze()
    print("Successfully built to build/")
