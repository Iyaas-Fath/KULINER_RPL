import csv
from collections import Counter
from functools import lru_cache
from pathlib import Path

SURVEY_FILE = Path(__file__).resolve().parent / "survey_votes.csv"
ANSWER_COLUMN_HINT = "terenak"
# Responden kadang menulis "bakso", sedangkan nama menu memakai "Baso".
SPELLING_ALIASES = {"bakso": "baso"}


def normalize(text: str) -> str:
    words = text.lower().split()
    return " ".join(SPELLING_ALIASES.get(word, word) for word in words)


@lru_cache(maxsize=1)
def _read_answers(path: str, mtime_ns: int) -> tuple[str, ...]:
    """mtime_ns ikut jadi kunci cache supaya CSV yang diganti langsung terbaca tanpa restart."""
    with open(path, encoding="utf-8-sig", newline="") as survey_file:
        rows = list(csv.reader(survey_file))
    if not rows:
        return ()
    header, body = rows[0], rows[1:]
    column = next((i for i, name in enumerate(header) if ANSWER_COLUMN_HINT in name.lower()), 0)
    return tuple(normalize(row[column]) for row in body if len(row) > column and row[column].strip())

 
def count_votes(dishes: list[dict], path: Path = SURVEY_FILE) -> tuple[dict[str, int], int]:
    """Mengembalikan (suara per slug, jumlah responden); jawaban dicocokkan ke nama menu Bahasa Indonesia."""
    if not path.exists():
        return {}, 0
    answers = _read_answers(str(path), path.stat().st_mtime_ns)
    tally = Counter(answers)
    return {dish["slug"]: tally[normalize(str(dish["name"][0]))] for dish in dishes}, len(answers)


def vote_label(votes: int, respondents: int, lang: str) -> str:
    if lang == "id":
        return f"Dipilih {votes} dari {respondents} responden"
    return f"Chosen by {votes} of {respondents} respondents"
