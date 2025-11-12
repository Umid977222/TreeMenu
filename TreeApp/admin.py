from django.contrib import admin
from .models import MenuItem


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("title", "menu_name", "parent", "order", "named_url", "url")
    list_filter = ("menu_name",)
    search_fields = ("title", "menu_name", "named_url", "url")
    ordering = ("menu_name", "order")
    fields = ("menu_name", "title", "parent", "order", "named_url", "named_url_kwargs", "url")
