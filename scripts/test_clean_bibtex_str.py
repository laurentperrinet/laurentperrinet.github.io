"""Tests for `clean_bibtex_str`, on fragments taken from the CV BibTeX files.

Run from the repository root with: `pytest scripts/test_clean_bibtex_str.py`
(needs the `academic` package, which brings `bibtexparser`).
"""
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
from update_metadata import clean_bibtex_str  # noqa: E402


def test_emphasis_becomes_markdown():
    assert clean_bibtex_str(r"\emph{Computational Neuroscience} aims") == "*Computational Neuroscience* aims"
    assert clean_bibtex_str(r"in {\em Nature Neuroscience} {\bf 5}") == "in *Nature Neuroscience* **5**"


def test_dashes_and_tildes():
    # Franciosini20cosyne, Perrinet26neurocomp, Boutin20sigma
    assert clean_bibtex_str("pp. 855--871") == "pp. 855–871"
    assert clean_bibtex_str("memory --- the ability") == "memory — the ability"
    assert clean_bibtex_str("(V1~&~V2)") == "(V1 & V2)"


def test_math_is_kept_and_degrees_are_plain():
    # Rentzeperis23 (title), Barthelemy22, Mansour18vss
    assert clean_bibtex_str(r"Beyond $\ell_1$ sparse coding") == r"Beyond $\ell_1$ sparse coding"
    assert clean_bibtex_str(r"a small ($<$20$\,^∘$ diameter)") == "a small (<20° diameter)"
    assert clean_bibtex_str(r"(range: 0.05-8$\,^∘$/s)") == "(range: 0.05-8°/s)"
    assert clean_bibtex_str(r"reaches $F_1$ scores") == r"reaches $F_1$ scores"


def test_urls_are_verbatim():
    assert clean_bibtex_str("see https://example.org/~user/a--b now") == "see https://example.org/~user/a--b now"


def test_quotes_survive_a_yaml_round_trip():
    # Ladret18gdr: quotes used to come out as a literal \" on the page
    text = clean_bibtex_str('so called "ring models". Nonetheless')
    assert text == 'so called "ring models". Nonetheless'
    assert yaml.safe_load(yaml.dump({"abstract": text}, allow_unicode=True))["abstract"] == text


def test_whitespace_is_flattened():
    assert clean_bibtex_str("two\nlines\tand\r") == "two lines and"
