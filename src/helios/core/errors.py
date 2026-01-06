"""Exception hierarchy used across Helios packages."""


class HeliosError(Exception):
    """Base class for every error raised by Helios."""


class IngestError(HeliosError):
    """Raised when a telemetry source cannot be parsed."""


class DispatchError(HeliosError):
    """Raised when a schedule cannot be published."""


class StorageError(HeliosError):
    """Raised when persistence fails."""
