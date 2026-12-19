"""Adapter Pattern yordamida bildirishnoma yuborish tizimi."""

from .adapters import EmailAdapter, TelegramAdapter
from .clients import EmailClient, TelegramClient
from .manager import NotificationManager
from .services import NotificationService, SmsNotificationService

__all__ = [
    "NotificationService",
    "SmsNotificationService",
    "TelegramClient",
    "EmailClient",
    "TelegramAdapter",
    "EmailAdapter",
    "NotificationManager",
]
