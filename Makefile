main:
		uv run main.py

format:
		uv run ruff check --fix .
		uv format --preview-features format
