from week1.core.pipeline import Pipeline
from week1.core.text_processor import TextProcessor
from week1.core.chunker import Chunker
from week1.config.settings import app_settings
def test_pipeline():
    text="Hello AI Engineer! This is a test for the pipeline. Let's see how it works. We will process this text, chunk it, and then run it through the pipeline."
    processor = TextProcessor(text,config=app_settings.to_dict())
    chunker = Chunker(config=app_settings.to_dict())

    pipeline = Pipeline(
        processor.process,
        chunker.chunk
    )

    result = pipeline.run()

    assert isinstance(result, list)
    assert len(result) > 0
