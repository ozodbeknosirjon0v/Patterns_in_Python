"""Adapterlar: tashqi mijozlarni NotificationService ko'rinishiga keltiradi."""

from .clients import EmailClient, TelegramClient
from .services import NotificationService


class TelegramAdapter(NotificationService):
    """TelegramClient uchun adapter (Object Adapter, kompozitsiya orqali)."""

    def __init__(self, client: TelegramClient) -> None:
        self._client = client

    def send(self, recipient: str, message: str) -> None:
        # recipient -> chat_id, message -> text
        self._client.send_telegram_message(chat_id=recipient, text=message)


class EmailAdapter(NotificationService):
    """EmailClient uchun adapter.

    Interfeysda ``subject`` parametri yo'q, shuning uchun uni adapter
    o'zi qo'shadi (standart qiymat yoki konstruktor orqali berilgan qiymat).
    """

    DEFAULT_SUBJECT = "Bildirishnoma"

    def __init__(self, client: EmailClient, subject: str = DEFAULT_SUBJECT) -> None:
        self._client = client
        self._subject = subject

    def send(self, recipient: str, message: str) -> None:
        self._client.send_email(
            email_address=recipient,
            subject=self._subject,
            body=message,
        )
