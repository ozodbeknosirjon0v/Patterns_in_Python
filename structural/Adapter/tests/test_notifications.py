import unittest
from unittest.mock import MagicMock

from notification_adapter import (
    EmailAdapter,
    EmailClient,
    NotificationManager,
    NotificationService,
    SmsNotificationService,
    TelegramAdapter,
    TelegramClient,
)


class TestAdapters(unittest.TestCase):
    def test_telegram_adapter_calls_client(self):
        client = MagicMock(spec=TelegramClient)
        TelegramAdapter(client).send("42", "salom")
        client.send_telegram_message.assert_called_once_with(chat_id="42", text="salom")

    def test_email_adapter_uses_default_subject(self):
        client = MagicMock(spec=EmailClient)
        EmailAdapter(client).send("a@b.uz", "matn")
        client.send_email.assert_called_once_with(
            email_address="a@b.uz", subject="Bildirishnoma", body="matn"
        )

    def test_email_adapter_custom_subject(self):
        client = MagicMock(spec=EmailClient)
        EmailAdapter(client, subject="Muhim").send("a@b.uz", "matn")
        client.send_email.assert_called_once_with(
            email_address="a@b.uz", subject="Muhim", body="matn"
        )

    def test_all_services_share_interface(self):
        for service in (
            SmsNotificationService(),
            TelegramAdapter(TelegramClient()),
            EmailAdapter(EmailClient()),
        ):
            self.assertIsInstance(service, NotificationService)


class TestNotificationManager(unittest.TestCase):
    def test_delegates_to_service(self):
        service = MagicMock(spec=NotificationService)
        NotificationManager(service).notify("user", "xabar")
        service.send.assert_called_once_with("user", "xabar")

    def test_rejects_wrong_type(self):
        with self.assertRaises(TypeError):
            NotificationManager(TelegramClient())

    def test_rejects_empty_values(self):
        manager = NotificationManager(MagicMock(spec=NotificationService))
        with self.assertRaises(ValueError):
            manager.notify("", "xabar")
        with self.assertRaises(ValueError):
            manager.notify("user", "   ")

    def test_interface_cannot_be_instantiated(self):
        with self.assertRaises(TypeError):
            NotificationService()


if __name__ == "__main__":
    unittest.main()
