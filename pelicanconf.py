AUTHOR = "Kento Nozawa"
SITENAME = "Kento Nozawa"
SITEURL = ""

PATH = "content"
THEME = "theme"
TIMEZONE = "Asia/Tokyo"
DEFAULT_LANG = "en"

# A professional profile with a small writing archive.
ARTICLE_PATHS = ["posts"]
PAGE_PATHS = ["pages"]
DIRECT_TEMPLATES = ["writing"]
WRITING_SAVE_AS = "writing/index.html"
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
PAGE_URL = ""
PAGE_SAVE_AS = "index.html"

# Render the profile directly as the index page.
DIRECT_TEMPLATES = ["index", "writing"]
INDEX_SAVE_AS = "index.html"
