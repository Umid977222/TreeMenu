1) Меню реализовано через template tag — {% draw_menu 'main_menu' %} реализовано в templatetags/menu_tags.py.

2) Логика в mark_active_and_expand: помечаем активный пункт (по request.path), его родителей — expanded=True,
и первых детей активного узла — expanded=True. Шаблон использует классы expanded/active и может управляться CSS/JS.

3) Хранится в БД. — модель MenuItem хранит пункты меню. Можно иметь множество меню (поле menu_name).

4) Редактируется в стандартной админке Django — admin.py регистрирует MenuItemAdmin.

5) Активный пункт меню определяется исходя из URL текущей страницы — draw_menu берет request.path и сравнивает с
url_resolved (reverse или явный URL). Можно расширить логику сравнения (startswith, regex), если нужно.

6) Меню на одной странице может быть несколько. Они определяются по названию. — menu_name как ключ.
Вызывается {% draw_menu 'sidebar' %} и {% draw_menu 'footer' %} и т.д.

7) При клике происходит переход по заданному в нём URL (явному или named). — resolve_item_url сначала пытает
reverse(named_url), затем fallback на url. Поддерживаются named_url_kwargs в виде текстового словаря
(вводится в админке в поле named_url_kwargs).

8) На отрисовку каждого меню требуется ровно 1 запрос к БД. — в draw_menu выполняется ровно один запрос
MenuItem.objects.filter(menu_name=menu_name).order_by(...). Всё остальное (построение дерева, вычисление resolved urls,
выставление флагов) делается в памяти.