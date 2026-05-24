# 🛡️ CentauraBot

Telegram-бот для мессенджера **Centaura** — защищённого анонимного мессенджера с E2EE.

Бот показывает информацию о проекте, фичах, криптографии и дорожной карте.
Для просмотра обновлений требуется подписка на официальный канал.

## ✨ Возможности

- 📖 Подробное описание мессенджера
- ⚡ Список фичей с красивым оформлением
- 🔐 Раздел про криптографический стек
- 🗺 Дорожная карта проекта
- 📰 Лента обновлений (только для подписчиков канала)
- 📢 Кнопка подписки и проверка подписки
- 💬 Контакты команды
- Красивые inline-меню с навигацией «назад»

## 🚀 Запуск

### 1. Установи зависимости

```bash
pip install -r requirements.txt
```

### 2. Создай бота в [@BotFather](https://t.me/BotFather)

Получи `BOT_TOKEN`.

### 3. Создай канал и добавь туда бота как админа

Без админ-прав бот не сможет проверять подписку через `getChatMember`.

### 4. Настрой `.env`

```bash
cp .env.example .env
```

Заполни:

```
BOT_TOKEN=123456:ABC...
CHANNEL_USERNAME=@centaura_channel
CHANNEL_URL=https://t.me/centaura_channel
ADMIN_ID=123456789
```

### 5. Запусти

```bash
python bot.py
```

## 🧩 Структура

```
centaurabot/
├── bot.py              # точка входа, polling
├── config.py           # загрузка .env
├── handlers.py         # все хендлеры (команды + callback)
├── keyboards.py        # inline-клавиатуры
├── subscription.py     # проверка подписки на канал
├── texts.py            # все тексты бота
├── updates.py          # лента обновлений
├── requirements.txt
└── .env.example
```

## 🛠 Как добавить новое обновление

Открой `updates.py` и добавь запись в начало списка `UPDATES`:

```python
Update(
    date="2026-06-01",
    version="v1.0.0",
    title="🎉 Заголовок",
    body="Описание обновления.",
),
```

## 📦 Стек

- Python 3.11+
- [aiogram 3.x](https://docs.aiogram.dev/) — асинхронный фреймворк для Telegram Bot API
- python-dotenv — конфигурация через `.env`
