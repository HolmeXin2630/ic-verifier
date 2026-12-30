PYTHON ?= python3
# Use a pre-installed CLI offline (including a local npm install), or fetch the tested version.
export PATH := $(CURDIR)/node_modules/.bin:$(PATH)
INSTALL_TESTS = $(PYTHON) -m unittest discover -s tests -p test_install.py -v

.PHONY: test test-install test-sv
test: test-install test-sv

test-install:
	@if command -v skills >/dev/null; then \
		$(INSTALL_TESTS); \
	else \
		npx --yes --package=skills@1.12.1 -- $(INSTALL_TESTS); \
	fi

test-sv:
	$(PYTHON) -m unittest discover -s tests -p test_sv.py -v
