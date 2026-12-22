# 🌍 Language Translation App

A Streamlit app that translates text between 10 languages with open-source models. It runs locally and needs no API key.

## Features

- English, French, German, Spanish, Italian, Portuguese, Russian, Chinese, Japanese and Arabic, in any combination
- Keeps line breaks in longer texts

## How it works

The app uses the [Helsinki-NLP OPUS-MT](https://huggingface.co/Helsinki-NLP) models, and [FuguMT](https://huggingface.co/staka/fugumt-en-ja) for English to Japanese. There is no direct model for every pair, so pairs without English are translated through English. Text is split into sentences, because that is what the models were trained on.

## Getting started

You need Python 3.11 to 3.13.

```bash
git clone https://github.com/Aamirk4560/language-translation-app.git
cd language-translation-app
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The app opens at http://localhost:8501.

## Project structure

| File | Purpose |
|---|---|
| `app.py` | Streamlit interface |
| `translator.py` | Model choice and translation |
| `test_translator.py` | Tests |

## Tests

```bash
pip install pytest
python -m pytest
```

## Limitations

- The first use of a language pair downloads a model of roughly 300 MB (more for English to Portuguese).
- Translating through English can lose details such as formal and informal address.
- `torch` is limited to 2.8 because some of these models use an old file format that the newest versions refuse to load.

## Author

Aamir Ali ([@Aamirk4560](https://github.com/Aamirk4560))
