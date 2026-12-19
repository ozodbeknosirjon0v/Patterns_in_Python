"""Target interfeys va unga to'g'ridan-to'g'ri mos keladigan SMS xizmati."""

from abc import ABC, abstractmethod


class NotificationService(ABC):
    """Barcha bildirishnoma xizmatlari uchun umumiy interfeys (Target)."""

    @abstractmethod
    def send(self, recipient: str, message: str) -> None:
        """Qabul qiluvchiga xabar yuboradi."""
        raise NotImplementedError


class SmsNotificationService(NotificationService):
    """SMS xizmati interfeysga mos, shuning uchun adapter talab qilinmaydi."""

    def send(self, recipient: str, message: str) -> None:
        print(f"[SMS] {recipient} raqamiga yuborildi: {message}")
