AUTHOR = "Kento Nozawa"
SITENAME = "Kento Nozawa"
SITEURL = ""

PATH = "content"
THEME = "theme"
TIMEZONE = "Asia/Tokyo"
DEFAULT_LANG = "ja"

# A professional profile with a small writing archive.
ARTICLE_PATHS = ["posts"]
PAGE_PATHS = ["pages"]
DIRECT_TEMPLATES = ["blog"]
BLOG_SAVE_AS = "blog/index.html"
ARTICLE_URL = "{date:%Y}/{date:%m}/{slug}/"
ARTICLE_SAVE_AS = "{date:%Y}/{date:%m}/{slug}/index.html"
DEFAULT_CATEGORY = "Writing"
CATEGORY_SAVE_AS = ""
TAG_SAVE_AS = ""
AUTHOR_SAVE_AS = ""
ARCHIVES_SAVE_AS = ""

FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Replace these two placeholders before publishing.
CV_URL = "https://drive.google.com/file/d/1KKPyIAXNM9xs7kyD9qyBtCKZUUkZZd4a/view?usp=sharing"
GOOGLE_SCHOLAR_URL = "https://scholar.google.co.uk/citations?user=DSdjj8AAAAAJ&hl=ja"
GITHUB_URL = "https://github.com/nzw0301"

DEFAULT_PAGINATION = False
RELATIVE_URLS = True

# The single profile page is the site root.
PAGE_URL = "{slug}/"
PAGE_SAVE_AS = "{slug}/index.html"

# Render the profile directly as the index page.
DIRECT_TEMPLATES = ["index", "blog"]
INDEX_SAVE_AS = "index.html"
STATIC_PATHS = ["assets", "notes"]

MARKDOWN = {
    "extension_configs": {
        "markdown.extensions.codehilite": {"css_class": "highlight"},
        "markdown.extensions.extra": {},
        "markdown.extensions.meta": {},
        "pymdownx.arithmatex": {"generic": True},
    },
    "output_format": "html5",
}

PROFILE_PARAGRAPHS = [
    "Kento Nozawa is an engineer at Preferred Networks, Inc., seconded to Noetra Inc. At Preferred Networks, he works on post-training in-house large language models, including models for speech recognition, machine translation, and general-purpose assistance.",
]

FILENAME_METADATA = r"(?P<date>\d{4}-\d{2}-\d{2})-(?P<slug>.+)"
DEFAULT_METADATA = {"language": "ja"}
