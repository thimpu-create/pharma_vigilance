import pandas as pd
import os


class BaseFAERSParser:
    """
    Base parser for all FAERS TXT files.
    """

    def __init__(self, filepath, chunk_size=10000, **kwargs):
        self.filepath = filepath
        self.chunk_size = chunk_size
        self.context = kwargs   # store extra metadata

    def parse(self):
        if not os.path.exists(self.filepath):
            raise FileNotFoundError(f"FAERS file not found: {self.filepath}")

        reader = pd.read_csv(
            self.filepath,
            sep='$',
            encoding='latin1',
            dtype=str,
            on_bad_lines='skip',
            chunksize=self.chunk_size
        )

        for chunk in reader:
            chunk = chunk.fillna("")
            batch = []

            for row_dict in chunk.to_dict(orient="records"):
                mapped = self.map_row(row_dict)
                if mapped:
                    batch.append(mapped)

            if batch:
                yield batch

    def map_row(self, row_dict):
        raise NotImplementedError("Child parser must implement map_row()")
