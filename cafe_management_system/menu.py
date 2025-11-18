import json
from dataclasses import dataclass, asdict
from typing import List, Optional
from pathlib import Path


@dataclass
class MenuItem:
    id: int
    name: str
    price: float
    category: str
    stock: int = 0


class Menu:
    def __init__(self, path: str = None):
        self.path = Path(path) if path else Path(__file__).parent / "data" / "menu.json"
        self.items: List[MenuItem] = []
        self._load()

    def _load(self):
        if self.path.exists():
            try:
                with open(self.path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                self.items = [MenuItem(**it) for it in data]
            except Exception:
                self.items = []
        else:
            self.items = []

    def save(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump([asdict(i) for i in self.items], f, indent=2)

    def list_items(self) -> List[MenuItem]:
        return list(self.items)

    def get(self, item_id: int) -> Optional[MenuItem]:
        for it in self.items:
            if it.id == item_id:
                return it
        return None

    def add_item(self, name: str, price: float, category: str, stock: int = 0) -> MenuItem:
        next_id = max((i.id for i in self.items), default=0) + 1
        item = MenuItem(next_id, name, price, category, stock)
        self.items.append(item)
        self.save()
        return item

    def remove_item(self, item_id: int) -> bool:
        before = len(self.items)
        self.items = [i for i in self.items if i.id != item_id]
        if len(self.items) < before:
            self.save()
            return True
        return False

    def change_stock(self, item_id: int, delta: int) -> bool:
        it = self.get(item_id)
        if not it:
            return False
        it.stock = max(0, it.stock + delta)
        self.save()
        return True
