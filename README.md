# AI Automation Starter Kit

A beginner-friendly, open-source collection of small Python utilities and n8n workflow examples. The goal is to help beginners learn automation through tools they can run, test, understand, and improve.

## Project status

This project is an early-stage learning toolkit. Contributions, bug reports, and practical beginner-focused examples are welcome.

## What's included

- `text_cleaner.py` — normalize whitespace in a UTF-8 text file.
- `csv_summary.py` — report the row count, column names, and empty cells in a CSV file.
- `test_text_cleaner.py` — unit tests for the text-cleaning function.
- `manual-trigger-example.json` — a minimal n8n Manual Trigger workflow example.
- `sample.csv` — sample data for trying the CSV utility.
- `ROADMAP.md` — planned improvements.
- `CONTRIBUTING.md` — guidelines for contributing.

## Requirements

- Python 3.9 or newer
- No third-party Python packages are required for the current utilities.
- n8n is optional and only needed to import and try the workflow example.

## Quick start

Clone the repository, then run these commands from its root directory:

```bash
python text_cleaner.py sample.txt
python text_cleaner.py sample.txt --output cleaned.txt
python csv_summary.py sample.csv
python -m unittest discover -v
```

`sample.txt` is an example input you can create yourself. The CSV command uses the included `sample.csv` file.

## Safety

Never commit passwords, API keys, access tokens, personal information, or private data. Review any workflow before activating it, and use test data when learning.

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md), check [ROADMAP.md](ROADMAP.md), and open an issue before starting a large change.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
