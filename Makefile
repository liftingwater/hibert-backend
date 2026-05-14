.PHONY: venv install run

venv:
	pyenv activate hibert_3.11

install:
	pip install -r requirements.txt

run:
	uvicorn main:app --reload --host 0.0.0.0 --port 8000
