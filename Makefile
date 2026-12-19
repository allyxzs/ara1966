.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1966 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1966 demo
grafico:
	./bin/ara1966 grafico assets/grafico.svg
serve:
	./bin/ara1966 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1966 grafico /tmp/ara1966-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1966-grafico-check.svg
	./bin/ara1966 demo > /dev/null
	./bin/ara1966 atlas exemplo/atlas.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
