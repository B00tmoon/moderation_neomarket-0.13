from __future__ import annotations

import os
import sys

from django.apps import AppConfig


class ModerationConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "moderation"

    def ready(self) -> None:
        argv = " ".join(sys.argv).lower()
        if any(cmd in argv for cmd in ("migrate", "makemigrations", "shell", "collectstatic")):
            return
        if os.environ.get("MODERATION_OUTBOX_WORKER", "1") in {"0", "false", "False"}:
            return
        try:
            from moderation.views import start_outbox_redelivery_worker

            start_outbox_redelivery_worker()
        except Exception:
            pass
