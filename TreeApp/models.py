from django.db import models
from django.core.exceptions import ValidationError
import ast


class MenuItem(models.Model):
    """
    Древовидный пункт меню.
    - menu_name: название меню.
    - parent: ссылка на родителя (nullable).
    - title: текст пункта.
    - url: явный URL — если задан, при клике будет использоваться он.
    - named_url: имя URL (reverse) — если задан, будет использовано в приоритете перед url.
    - named_url_kwargs: словарь kwargs для reverse в строковом виде.
    - order: порядок в пределах уровня.
    """
    menu_name = models.CharField(max_length=100, db_index=True)
    parent = models.ForeignKey("self", null=True, blank=True, related_name="children", on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    url = models.CharField(max_length=500, blank=True, help_text="Прямой URL (относительный или абсолютный).")
    named_url = models.CharField(max_length=200, blank=True, help_text="Имя маршрута (named URL) для reverse().")
    named_url_kwargs = models.TextField(blank=True, help_text='Опционально: kwargs для named_url в виде словаря')
    order = models.IntegerField(default=0, db_index=True)

    class Meta:
        ordering = ("menu_name", "order", "id")

    def __str__(self):
        return f"{self.menu_name} — {self.title}"

    def clean(self):
        if not (self.url or self.named_url):
            pass
        if self.named_url_kwargs:
            try:
                val = ast.literal_eval(self.named_url_kwargs)
                if not isinstance(val, dict):
                    raise ValidationError("named_url_kwargs должно быть словарём")
            except Exception as e:
                raise ValidationError(f"named_url_kwargs: неверный формат: {e}")
