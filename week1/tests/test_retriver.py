
from week1.core.retriever import Retriever
from week1.config.settings import app_settings

config=app_settings.to_dict()

def test_retriever_basic():
    chunks = [
        ["ai", "engineer"],
        ["machine", "learning"],
        ["data", "science"]
    ]

    retriever = Retriever(chunks,config=config)

    results = retriever.search("ai engineer")

    assert len(results) == 1
    assert results[0][1] == ["ai", "engineer"]
