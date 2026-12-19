# Adapter Pattern — Bildirishnoma tizimi (Python)

SMS, Telegram va Email xizmatlari bitta `NotificationService` interfeysi orqali ishlaydi.
`TelegramClient` va `EmailClient` klasslarini o'zgartirib bo'lmagani uchun ular
`TelegramAdapter` va `EmailAdapter` orqali interfeysga moslashtirilgan.

## Tuzilma

| Rol | Klass |
|---|---|
| Target | `NotificationService` (abstrakt klass) |
| Adaptee | `TelegramClient`, `EmailClient` |
| Adapter | `TelegramAdapter`, `EmailAdapter` |
| Client | `NotificationManager` |

`NotificationManager` ichida if/else yo'q — u faqat interfeys bilan ishlaydi.

## Ishga tushirish

```bash
python main.py
python -m unittest discover -v
```

Python 3.9+ talab qilinadi, tashqi kutubxonalar kerak emas.
