from typing import Generator
import logging


class StreamingFileReader:
    def __init__(self, file_path: str, min_length: int = 1):
        self.file_path = file_path
        self.min_length = min_length

    def read(self) -> Generator[str, None, None]:
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()

                    if len(line) >= self.min_length:
                        yield line

        except FileNotFoundError:
            logging.error(f"File not found: {self.file_path}")
        except Exception as e:
            logging.error(f"Error reading file: {e}")
