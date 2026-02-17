"""Ingest pipeline orchestration.

TODO: move the retry loop here once the readers expose a stable interface.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import Iterable

from helios.core.errors import IngestError
from helios.ingest.readers.csv_reader import CsvTelemetryReader
from helios.ingest.readers.parquet_reader import ParquetTelemetryReader

LOG = logging.getLogger(__name__)


@dataclass
class IngestStats:
    accepted: int = 0
    rejected: int = 0
    sources: list[str] = field(default_factory=list)


class IngestPipeline:
    """Run a list of sources through the appropriate reader."""

    def __init__(self, staging_dir: str) -> None:
        self.staging_dir = staging_dir
        self.stats = IngestStats()

    def _reader_for(self, uri: str):
        if uri.endswith(".csv") or uri.endswith(".csv.gz"):
            return CsvTelemetryReader(uri)
        if uri.endswith(".parquet"):
            return ParquetTelemetryReader(uri)
        raise IngestError(f"unsupported source: {uri}")

    def run(self, uris: Iterable[str]) -> IngestStats:
        for uri in uris:
            reader = self._reader_for(uri)
            # TODO: flush the staging buffer on shutdown
            for record in reader.read():
                if not record.get("meter_id"):
                    self.stats.rejected += 1
                    continue
                self.stats.accepted += 1
            self.stats.sources.append(uri)
        return self.stats

    def close(self) -> None:
        # FIXME: emit a final checkpoint marker for the staging buffer
        LOG.info("ingest finished: %s", self.stats)
