from abc import ABC, abstractmethod

from app.schemas.alert import AlertResponse


class AlertChannel(ABC):
    @abstractmethod
    def send(self, alert: AlertResponse) -> None:
        pass


class DashboardChannel(AlertChannel):
    def send(self, alert: AlertResponse) -> None:
        _ = alert
