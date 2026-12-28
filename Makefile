.PHONY: preview

VENV := /tmp/personal-site-venv

preview:
	@$(VENV)/bin/python -c "import pelican" 2>/dev/null || (rm -rf $(VENV) && python3 -m venv $(VENV) && $(VENV)/bin/pip install -r requirements.txt)
	$(VENV)/bin/pelican content -s pelicanconf.py -o /tmp/personal-site-output --autoreload --listen
