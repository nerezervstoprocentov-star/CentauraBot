"""Лента обновлений мессенджера. Самые новые — сверху."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Update:
    date: str
    version: str
    title: str
    body: str


UPDATES: list[Update] = [
    Update(
        date="2026-05-20",
        version="v0.9.0",
        title="🎭 Маскировка WebSocket",
        body=(
            "Трафик теперь маскируется под загрузку картинки "
            "<code>/__c.gif</code>. DPI и провайдер не отличают."
        ),
    ),
    Update(
        date="2026-05-10",
        version="v0.8.2",
        title="💣 Self-destruct таймер",
        body=(
            "Добавили выбор времени жизни сообщения: "
            "5 сек / 1 мин / 1 час / 1 день. После — стирается с обоих устройств."
        ),
    ),
    Update(
        date="2026-04-28",
        version="v0.8.0",
        title="🔄 Double Ratchet",
        body=(
            "Подключён протокол Double Ratchet — "
            "forward secrecy и post-compromise security из коробки."
        ),
    ),
    Update(
        date="2026-04-15",
        version="v0.7.0",
        title="🧠 Сервер без диска",
        body=(
            "Полностью убрали БД. Все эфемерные данные живут в RAM. "
            "Рестарт сервера = чистый лист."
        ),
    ),
    Update(
        date="2026-04-01",
        version="v0.6.0",
        title="🕊️ Анонимная регистрация",
        body=(
            "Никаких email и SMS. Идентификация по Ed25519 ключу, "
            "сгенерированному на клиенте."
        ),
    ),
]


def render_updates(limit: int = 5) -> str:
    parts = [
        "📰 <b>Последние обновления Centaura</b>",
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━",
        "",
    ]
    for u in UPDATES[:limit]:
        parts.append(f"<b>{u.title}</b>")
        parts.append(f"<code>{u.version}</code> · <i>{u.date}</i>")
        parts.append(u.body)
        parts.append("")
    parts.append("<i>📢 Подробности — в канале.</i>")
    return "\n".join(parts)
