from django import template
from django.urls import reverse, NoReverseMatch
from ..TreeApp.models import MenuItem
import ast

register = template.Library()


def resolve_item_url(item):
    """
    сначала named_url, затем url, иначе None.
    """
    if item.named_url:
        kwargs = {}
        if item.named_url_kwargs:
            try:
                kwargs = ast.literal_eval(item.named_url_kwargs)
                if not isinstance(kwargs, dict):
                    kwargs = {}
            except Exception:
                kwargs = {}
        try:
            return reverse(item.named_url, kwargs=kwargs)
        except NoReverseMatch:
            # если reverse не сработал — fallback на явный url (если есть)
            pass
    if item.url:
        return item.url
    return None


def build_tree(items_qs):
    """
    Построить дерево из queryset'а MenuItem (в памяти) — ровно 0 дополнительных запросов.
    Возвращаем список корней
    """
    items = list(items_qs)  # single DB query happens before calling
    by_id = {i.id: i for i in items}
    for i in items:
        i.children = []
        i.url_resolved = resolve_item_url(i)
        i.active = False
        i.expanded = False

    roots = []
    for i in items:
        if i.parent_id and i.parent_id in by_id:
            parent = by_id[i.parent_id]
            parent.children.append(i)
        else:
            roots.append(i)
    return roots, by_id


def mark_active_and_expand(by_id, current_path):
    """
    Найти активный пункт(ы) по current_path и выставить флаги:
    """
    active_nodes = []
    for i in by_id.values():
        if i.url_resolved:
            if i.url_resolved == current_path:
                active_nodes.append(i)

    for node in active_nodes:
        node.active = True
        parent_id = node.parent_id
        while parent_id:
            parent = by_id.get(parent_id)
            if not parent:
                break
            parent.expanded = True
            parent_id = parent.parent_id
        node.expanded = True
        for ch in getattr(node, "children", []):
            ch.expanded = True


@register.inclusion_tag("tree_menu/menu.html", takes_context=True)
def draw_menu(context, menu_name):
    """
    Тemplatetag: {% draw_menu 'main_menu' %}
    Возвращает контекст для renderer шаблона меню.
    """
    request = context.get("request")
    current_path = request.path if request else ""

    qs = MenuItem.objects.filter(menu_name=menu_name).order_by("order", "id")
    roots, by_id = build_tree(qs)

    mark_active_and_expand(by_id, current_path)

    return {
        "menu_roots": roots,
        "menu_name": menu_name,
        "request": request,
    }
