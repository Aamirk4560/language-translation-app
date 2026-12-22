"""Translation with open-source Marian models, mostly Helsinki-NLP OPUS-MT.

There is no direct model for every language pair, so pairs that do not include
English are translated in two steps, through English.
"""

import re
from functools import lru_cache

LANGUAGES = {
    "English": "en",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Chinese": "zh",
    "Japanese": "ja",
    "Arabic": "ar",
}

# Pairs whose model does not follow the usual opus-mt-{source}-{target} name.
SPECIAL_MODELS = {
    ("en", "pt"): "Helsinki-NLP/opus-mt-tc-big-en-pt",
    ("en", "ja"): "staka/fugumt-en-ja",
    ("pt", "en"): "Helsinki-NLP/opus-mt-ROMANCE-en",
}
# Models with several target languages need to be told which one to use.
TARGET_TOKENS = {("en", "pt"): ">>por<< ", ("en", "ar"): ">>ara<< "}
# This model repeats itself with beam search, but works well with greedy search.
GENERATION_OPTIONS = {("en", "ja"): {"num_beams": 1}}


def route(source: str, target: str) -> list[tuple[str, str]]:
    """Return the translation steps needed to go from source to target."""
    if source == target:
        return []
    if "en" in (source, target):
        return [(source, target)]
    return [(source, "en"), ("en", target)]


def model_name(source: str, target: str) -> str:
    return SPECIAL_MODELS.get((source, target), f"Helsinki-NLP/opus-mt-{source}-{target}")


@lru_cache(maxsize=4)
def load_model(name: str):
    from transformers import MarianMTModel, MarianTokenizer

    return MarianTokenizer.from_pretrained(name), MarianMTModel.from_pretrained(name)


def split_sentences(text: str) -> list[str]:
    """Split a line into sentences, because the models are trained on single sentences."""
    return [part.strip() for part in re.split(r"(?<=[.!?؟])\s+|(?<=[。！？])", text) if part.strip()]


def translate_step(text: str, source: str, target: str) -> str:
    tokenizer, model = load_model(model_name(source, target))
    prefix = TARGET_TOKENS.get((source, target), "")
    options = GENERATION_OPTIONS.get((source, target), {})
    lines = []
    for line in text.splitlines():
        sentences = [prefix + sentence for sentence in split_sentences(line)]
        if not sentences:
            lines.append("")
            continue
        inputs = tokenizer(sentences, return_tensors="pt", padding=True, truncation=True)
        output = model.generate(**inputs, max_new_tokens=512, **options)
        lines.append(" ".join(tokenizer.batch_decode(output, skip_special_tokens=True)))
    return "\n".join(lines)


def translate(text: str, source: str, target: str) -> str:
    for step in route(source, target):
        text = translate_step(text, *step)
    return text
