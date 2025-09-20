from django.core.management import BaseCommand

from users.models import User


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        if User.objects.filter(is_superuser=True):
            self.stdout.write(
                self.style.SUCCESS(f"Суперпользователь уже добавлен: {User.objects.filter(is_superuser=True)[0]}")
            )
        else:
            user = User.objects.create(
                email="admin@mail.ru",
                first_name="admin",
                is_staff=True,
                is_superuser=True,
                is_active=True,
            )
            user.set_password("123")
            user.save()

            self.stdout.write(self.style.SUCCESS(f"Успешно добавлен суперпользователь: {user.email}"))
