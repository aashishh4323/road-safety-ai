class DetectorUnavailableError(RuntimeError):
    """Raised when a detector is requested but unavailable."""


class InvalidVideoSourceError(ValueError):
    """Raised when a video source configuration is invalid."""
