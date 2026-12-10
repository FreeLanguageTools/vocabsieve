import pytest

from vocabsieve.tools import remove_punctuations


@pytest.mark.parametrize("raw, expected", [
    ("sana,", "sana"),
    ("talossa.", "talossa"),
    ("(koira)", "koira"),
    ("mitä?!", "mitä"),
    ("«kissa»…", "kissa"),
    ("[talo]", "talo"),
    # Underscores are dropped too: that is what upstream 96d6646 meant to add.
    ("foo_bar", "foobar"),
    ("_sana_", "sana"),
    ("sana_,", "sana"),
])
def test_strips_punctuation_and_underscores(raw, expected):
    assert remove_punctuations(raw) == expected


def test_leaves_plain_words_alone():
    assert remove_punctuations("paahtoleipää") == "paahtoleipää"
