from django.apps import AppConfig
from django.db.models.signals import post_migrate

def create_default_groups(sender, **kwargs):
    from django.contrib.auth.models import Group

    Group.objects.get_or_create(name="Volunteer")
    Group.objects.get_or_create(name="Caregiver")

class CatsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'cats'

    def ready(self):
        post_migrate.connect(create_default_groups, sender=self)