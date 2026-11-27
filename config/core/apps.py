from django.apps import AppConfig
from django.db import models


class CoreConfig(AppConfig):
    DEFAULT_AUTO_FIELD = models.BigAutoField
    name = 'core'

    def ready(self):
        import core.signals
