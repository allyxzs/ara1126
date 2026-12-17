.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1126 demo
grafico:
	./bin/ara1126 grafico assets/grafico.svg
serve:
	./bin/ara1126 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1126 grafico /tmp/ara1126-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1126-grafico-check.svg
	./bin/ara1126 demo > /dev/null
	./bin/ara1126 guide exemplo/guia.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
