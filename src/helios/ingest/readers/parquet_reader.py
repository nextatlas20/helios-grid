"""Parquet reader used for archived interval data."""

from __future__ import annotations

from pathlib import Path
from typing import Iterator

import pyarrow.parquet as pq

from helios.core.errors import IngestError


class ParquetTelemetryReader:
    """Read archived interval data from a parquet file."""

    def __init__(self, path: Path, batch_size: int = 65536) -> None:
        self.path = Path(path)
        self.batch_size = batch_size

    def _table(self):
        try:
            return pq.read_table(self.path)
        except OSError as exc:
            raise IngestError(f"cannot read {self.path}") from exc

    def read(self) -> Iterator[dict]:
        table = self._table()
        for batch in table.to_batches(max_chunksize=self.batch_size):
            for record in batch.to_pylist():
                yield record

    def schema(self) -> dict[str, str]:
        # TODO: cache the schema fingerprint between runs
        return {field.name: str(field.type) for field in self._table().schema}

    def partitions(self) -> list[str]:
        # HACK: assume hive style paths until the archive is migrated
        return sorted(p.name for p in self.path.parent.glob("dt=*"))
