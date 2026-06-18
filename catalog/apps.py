from django.apps import AppConfig
from django.db.models.signals import post_migrate


def create_content_manager_group(sender, **kwargs):
    from django.contrib.auth.models import Group, Permission
    from django.contrib.contenttypes.models import ContentType

    group, created = Group.objects.get_or_create(name='Контент-менеджер')

    if created:
        try:
            content_type = ContentType.objects.get(app_label='catalog', model='Product')
            permissions = Permission.objects.filter(content_type=content_type)

            group.permissions.set(permissions)
            print("Группа 'Контент-менеджер' успешно создана с правами на Product!")
        except ContentType.DoesNotExist:
            print("Ошибка: Модель 'Product' не найдена в приложении 'catalog'. Проверьте имя модели.")


class CatalogConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'catalog'

    def ready(self):
        post_migrate.connect(create_content_manager_group, sender=self)
