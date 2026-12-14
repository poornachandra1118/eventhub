from django.apps import AppConfig


class EventAttenderConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'event_attender'

    def ready(self):
        import event_attender.signals