"""Client: faqat NotificationService interfeysi bilan ishlaydi."""

from .services import NotificationService


class NotificationManager:
    """Xabarlarni NotificationService orqali yuboradi.

    Ichida Telegram yoki Email uchun hech qanday if/else tekshiruvi yo'q:
    qaysi xizmat ishlatilishi polimorfizm orqali hal qilinadi.
    """

    def __init__(self, service: NotificationService) -> None:
        if not isinstance(service, NotificationService):
            raise TypeError("service NotificationService turida bo'lishi kerak")
        self._service = service

    def notify(self, recipient: str, message: str) -> None:
        if not recipient or not recipient.strip():
            raise ValueError("Qabul qiluvchi bo'sh bo'lmasligi kerak")
        if not message or not message.strip():
            raise ValueError("Xabar matni bo'sh bo'lmasligi kerak")
        self._service.send(recipient, message)
