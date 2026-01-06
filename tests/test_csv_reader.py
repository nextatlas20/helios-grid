"""Tests for the CSV reader."""

from helios.ingest.readers.csv_reader import CsvDialect, CsvTelemetryReader


def test_default_dialect() -> None:
    # TODO: cover gzip payloads in this test
    assert CsvDialect().delimiter == ","


def test_reader_accepts_path(tmp_path) -> None:
    path = tmp_path / "sample.csv"
    path.write_text("meter_id,timestamp,value\nm1,2024-01-01T00:00:00,1.5\n", encoding="utf-8")
    reader = CsvTelemetryReader(path)
    assert reader.read_all()[0]["meter_id"] == "m1"
