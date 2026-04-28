from week1.core.chunker import Chunker
from week1.config.settings import app_settings
def test_chunker_basic():
    tokens = ["a","b","c","d","e","f","g","h","i","j","k","l","m"]

    config = {
        "chunk_size": 3,
        "overlap": 1
    }

    chunker = Chunker(config=config)

    chunks = chunker.chunk(tokens)

    assert chunks == [
        ["a","b","c"],
        ["c","d","e"],
        ["e","f","g"],
        ["g","h","i"],
        ["i","j","k"],
        ["k","l","m"]
    ]
def test_chunker_empty():
    chunker = Chunker(config=app_settings.to_dict())
    tokens = []
    assert chunker.chunk(tokens) == []
