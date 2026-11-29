from django.core.management.commands.runserver import Command as DjangoRunserver
from django.db.utils import InterfaceError, OperationalError


class Command(DjangoRunserver):
    def check_migrations(self):
        try:
            super().check_migrations()
        except (OperationalError, InterfaceError):
            self.stderr.write(
                self.style.WARNING(
                    "AWS no está disponible, Solo funciona Home y Inicio de sesion."
                )
            )