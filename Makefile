.PHONY: setup test lint run seed clean

setup:
	@test -f .env || cp .env.example .env
	@echo ".env ready"

test:
	PYTHONPATH=. pytest -q

lint:
	python3 tools/lint.py

run:
	PYTHONPATH=. python3 -m ledger.cli report

seed:
	PYTHONPATH=. python3 -m ledger.cli seed

clean:
	rm -f ledger.db
