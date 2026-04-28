from week1.core.text_processor import TextProcessor

config = {
    "lowercase": True,
    "min_length": 2
}

def test_text_processor_basic():
    text = "Hello AI!"
    processor = TextProcessor(text, config)

    tokens = list(processor.process())

    assert tokens == ["hello", "ai"]

def test_text_processor_empty():
    processor = TextProcessor("   ", config)
    tokens = list(processor.process())

    assert tokens == []
