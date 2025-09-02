from pathlib import Path
from strings import reverse

def get_test_data_path(filename: str) -> Path:
    return Path(__file__).parent / "test_data" / filename

def read_file(filename: str) -> str:
    return get_test_data_path(filename).read_text(encoding="utf-8")

def test_reverse_long_text():
    original = read_file("long_input.txt")
    expected = read_file("long_expected.txt")
    assert reverse(original) == expected
