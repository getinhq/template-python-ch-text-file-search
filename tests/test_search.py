from pathlib import Path
from src.search import search_file

def test_count(tmp_path: Path):
    p = tmp_path / 'sample.txt'
    p.write_text('Hello hello HELLO')
    assert search_file(p, 'hello') == 3
