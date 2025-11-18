import json
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import List, Dict
from pathlib import Path


@dataclass
class OrderItem:
    item_id: int
    name: str
    price: float
    qty: int


@dataclass
class Order:
    id: int
    items: List[OrderItem]
    total: float
    timestamp: str


class OrderManager:
    def __init__(self, path: str = None):
        self.path = Path(path) if path else Path(__file__).parent / "data" / "orders.json"
        self.orders: List[Order] = []
        self._load()

    def _load(self):
        if self.path.exists():
            try:
                with open(self.path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                self.orders = [Order(**o) for o in data]
            except Exception:
                self.orders = []
        else:
            self.orders = []

    def save(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump([asdict(o) for o in self.orders], f, indent=2)

    def next_id(self) -> int:
        return max((o.id for o in self.orders), default=0) + 1

    def place_order(self, items: List[OrderItem]) -> Order:
        total = sum(i.price * i.qty for i in items)
        ord = Order(self.next_id(), items, round(total, 2), datetime.now().isoformat())
        self.orders.append(ord)
        self.save()
        return ord

    def list_orders(self) -> List[Order]:
        return list(self.orders)
