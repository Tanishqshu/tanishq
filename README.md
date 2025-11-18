# Cafe Management System (Simple CLI)

This small Python project is a simple terminal-based cafe management system.

Features:
- View menu items
- Place orders (reduces stock)
- Persist orders and menu to JSON files
- Basic admin actions: add menu item, remove item, restock (password `admin`)

Run:

```bash
python -m cafe_management_system.main
```

Files of interest:
- `cafe_management_system/main.py` - CLI entrypoint
- `cafe_management_system/menu.py` - Menu and persistence
- `cafe_management_system/orders.py` - Orders persistence and manager
- `cafe_management_system/data/` - JSON data files

No external dependencies; uses Python standard library. Works with Python 3.8+
# tanishq