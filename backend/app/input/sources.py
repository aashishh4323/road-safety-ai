from abc import ABC, abstractmethod
from dataclasses import dataclass

from app.core.exceptions import InvalidVideoSourceError


@dataclass
class VideoSourceConfig:
    source_id: str
    uri: str


class VideoSource(ABC):
    def __init__(self, config: VideoSourceConfig):
        self.config = config

    @abstractmethod
    def read(self) -> object | None:
        pass


class FileSource(VideoSource):
    def read(self) -> object | None:
        return {"source": "file", "uri": self.config.uri}


class CameraSource(VideoSource):
    def read(self) -> object | None:
        return {"source": "camera", "uri": self.config.uri}


class RTSPSource(VideoSource):
    def read(self) -> object | None:
        if not self.config.uri.startswith("rtsp://"):
            raise InvalidVideoSourceError("RTSP sources must use rtsp:// URI")
        return {"source": "rtsp", "uri": self.config.uri}
