import translator
from translator import model_name, route, split_sentences, translate


def test_route_uses_english_as_pivot():
    assert route("en", "fr") == [("en", "fr")]
    assert route("fr", "de") == [("fr", "en"), ("en", "de")]
    assert route("en", "en") == []


def test_special_model_names():
    assert model_name("en", "ja") == "staka/fugumt-en-ja"
    assert model_name("en", "fr") == "Helsinki-NLP/opus-mt-en-fr"


def test_split_sentences():
    assert split_sentences("Hello there. How are you?") == ["Hello there.", "How are you?"]
    assert split_sentences("你好。你好吗？") == ["你好。", "你好吗？"]


def test_translate_chains_steps(monkeypatch):
    monkeypatch.setattr(translator, "translate_step", lambda text, s, t: f"{text}>{s}-{t}")
    assert translate("x", "fr", "de") == "x>fr-en>en-de"
