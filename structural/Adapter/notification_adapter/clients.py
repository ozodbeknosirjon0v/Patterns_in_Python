"""Tashqi kutubxonalar (Adaptee). Bu klasslarni o'zgartirib bo'lmaydi."""


class TelegramClient:
    """Telegram API mijozi."""

    def send_telegram_message(self, chat_id: str, text: str) -> None:
        print(f"[Telegram] chat_id={chat_id} ga yuborildi: {text}")


class EmailClient:
    """Email (SMTP) mijozi."""

    def send_email(self, email_address: str, subject: str, body: str) -> None:
        print(
            f"[Email] {email_address} manziliga yuborildi | "
            f"Mavzu: {subject} | Matn: {body}"
        )
