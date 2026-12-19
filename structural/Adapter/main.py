"""SMS, Telegram va Email orqali xabar yuborishni tekshirish."""

from notification_adapter import (
    EmailAdapter,
    EmailClient,
    NotificationManager,
    NotificationService,
    SmsNotificationService,
    TelegramAdapter,
    TelegramClient,
)


def main() -> None:
    notifications: list[tuple[NotificationService, str, str]] = [
        (SmsNotificationService(), "+998901234567", "Buyurtmangiz qabul qilindi"),
        (TelegramAdapter(TelegramClient()), "123456789", "Buyurtmangiz yo'lda"),
        (EmailAdapter(EmailClient()), "ali@example.com", "Buyurtmangiz yetkazildi"),
    ]

    for service, recipient, message in notifications:
        NotificationManager(service).notify(recipient, message)


if __name__ == "__main__":
    main()
