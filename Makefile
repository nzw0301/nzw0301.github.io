.PHONY: preview

VENV := /tmp/personal-site-venv

preview:
	@$(VENV)/bin/python -c "import pelican, pymdownx" 2>/dev/null || (rm -rf $(VENV) && uv venv $(VENV) && uv pip install --python $(VENV)/bin/python --exclude-newer "1 week" -r requirements.txt)
	$(VENV)/bin/pelican content -s pelicanconf.py -o /tmp/personal-site-output --autoreload --listen
