# AI Automation Starter Kit

A beginner-friendly collection of practical Python utilities and n8n workflow examples.

## What's included

- `python/text_cleaner.py` — normalize whitespace in a text file.
- `python/csv_summary.py` — summarize rows, columns, and empty cells in a CSV.
- `n8n/` — safe starter workflow templates and setup notes.
- `docs/` — contribution guide and project roadmap.

## Requirements

- Python 3.9 or newer
- n8n (optional, for workflow examples)

## Run the Python tools

```bash
python python/text_cleaner.py sample.txt
python python/csv_summary.py sample.csv
```

To save cleaned text to a new file:

```bash
python python/text_cleaner.py sample.txt --output cleaned.txt
```

## Safety

Never commit passwords, API keys, access tokens, or private data. Review n8n workflows before activating them.

## License

MIT. See [LICENSE](LICENSE).
