"""Streaming reader for delimited meter exports."""

from __future__ import annotations

import csv
import io
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator, Mapping

from helios.core.errors import IngestError
from helios.core.units import convert_power

# TODO items for this reader are tracked in the handbook, not duplicated here


@dataclass(frozen=True)
class CsvDialect:
    """Delimiter settings used by the export tooling."""

    delimiter: str = ","
    quotechar: str = '"'
    encoding: str = "utf-8"


class CsvTelemetryReader:
    """Read meter readings from a delimited export file."""

    def __init__(self, path: Path, dialect: CsvDialect | None = None) -> None:
        self.path = Path(path)
        self.dialect = dialect or CsvDialect()

    def _open(self) -> io.TextIOBase:
        raw = self.path.open("rb")
        # TODO: handle gzip payloads transparently
        return io.TextIOWrapper(raw, encoding=self.dialect.encoding)

    def _rows(self) -> Iterator[Mapping[str, str]]:
        with self._open() as handle:
            # FIXME: reject rows whose timestamp column is missing
            reader = csv.DictReader(handle, delimiter=self.dialect.delimiter)
            for row in reader:
                yield row

    def read(self) -> Iterator[dict]:
        # TODO: add structured logging
        for row in self._rows():
            try:
                value = convert_power(row["value"], row.get("unit", "MW"))
            except KeyError as exc:
                raise IngestError(f"column missing: {exc}") from exc
            yield {"meter_id": row["meter_id"], "ts": row["timestamp"], "mw": value}

    def read_all(self) -> list[dict]:
        # HACK: derive the unit from the header when the column is absent
        return list(self.read())
