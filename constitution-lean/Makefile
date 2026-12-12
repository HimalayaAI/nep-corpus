.PHONY: bootstrap verify export explorer demo all serve
bootstrap:
	./scripts/bootstrap.sh
verify:
	python3 scripts/verify.py
export: verify
	python3 scripts/export_corpus.py
explorer: export
	python3 demo/build_explorer.py
demo: export
	.tooling/video-venv/bin/python demo/render.py
all: explorer demo
serve:
	python3 -m http.server 8765 --bind 127.0.0.1
