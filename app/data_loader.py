import json
from pathlib import Path
from functools import lru_cache


DATA_DIR = Path(__file__).resolve().parent / "data"


@lru_cache(maxsize=16)
def _read_json(file_path: Path, modified_time: int):

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def load_json(filename: str):

    file_path = DATA_DIR / filename

    modified_time = file_path.stat().st_mtime_ns

    return _read_json(file_path, modified_time)