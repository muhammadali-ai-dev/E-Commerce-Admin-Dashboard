import json, os
from datetime import datetime
P, O = "products.json", "orders.json"
class Store:
    LOW_STOCK = 5
    def load(self, f):
        if not os.path.exists(f):
            return []
        with open(f) as file:
            return json.load(file)
    def save(self, f, data):
        with open(f, "w") as file:
            json.dump(data, file, indent=2)
    def login(self, user, pwd):
        return (user, pwd) == ("Ali16", "hashim55")
    # products
    def add_product(self, name, price, stock):
        self.save(P, self.load(P) + [{"name": name, "price": price, "stock": stock}])
    def update_product(self, i, name, price, stock):
        items = self.load(P)
        items[i] = {"name": name, "price": price, "stock": stock}
        self.save(P, items)
    def delete_product(self, i):
        items = self.load(P)
        items.pop(i)
        self.save(P, items)
    def restock(self, i, qty):
        items = self.load(P)
        items[i]["stock"] += qty
        self.save(P, items)
    # orders
    def place_order(self, i, customer, qty):
        items, orders = self.load(P), self.load(O)
        p = items[i]
        if qty < 1 or qty > p["stock"]:
            return False
        p["stock"] -= qty
        orders.append({"id": len(orders) + 1, "customer": customer, "product": p["name"], "quantity": qty,
                       "price": p["price"], "status": "Pending", "date": datetime.now().isoformat(timespec="minutes")})
        self.save(P, items)
        self.save(O, orders)
        return True
    def update_status(self, i, status):
        orders = self.load(O)
        if orders[i]["status"] == "Cancelled":
            return False
        orders[i]["status"] = status
        self.save(O, orders)
        return True
    def cancel_order(self, i):
        items, orders = self.load(P), self.load(O)
        o = orders[i]
        if o["status"] in ("Cancelled", "Delivered"):
            return False
        for p in items:
            if p["name"] == o["product"]:
                p["stock"] += o["quantity"]
        o["status"] = "Cancelled"
        self.save(P, items)
        self.save(O, orders)
        return True
    # inventory
    def low_stock(self):
        return [p for p in self.load(P) if p["stock"] < self.LOW_STOCK]
    def inventory(self):
        return [{"Product": p["name"], "Stock": p["stock"],
                 "Status": "Out of stock" if p["stock"] == 0 else "Low" if p["stock"] < self.LOW_STOCK else "In stock"}
                for p in self.load(P)]
    # dashboard
    def total(self, key, value):  # add up values of active orders, grouped by key
        out = {}
        for o in self.load(O):
            if o["status"] != "Cancelled":
                out[key(o)] = out.get(key(o), 0) + value(o)
        return out
    def sales_by_product(self):
        return self.total(lambda o: o["product"], lambda o: o["price"] * o["quantity"])
    def top_products(self):
        sold = self.total(lambda o: o["product"], lambda o: o["quantity"])
        return sorted(sold.items(), key=lambda x: -x[1])[:5]
    def daily_revenue(self):
        days = self.total(lambda o: o["date"][:10], lambda o: o["price"] * o["quantity"])
        return [days[d] for d in sorted(days)]
    def status_counts(self):
        statuses = [o["status"] for o in self.load(O)]
        return {s: statuses.count(s) for s in dict.fromkeys(statuses)}
    def funnel(self):
        c = self.status_counts()
        done = c.get("Delivered", 0)
        return [("Placed", sum(c.values())), ("Shipped", c.get("Shipped", 0) + done), ("Delivered", done)]
    def recent_activity(self):
        return [(f"{o['customer']} ordered {o['quantity']} x {o['product']}", o["date"].replace("T", " "))
                for o in self.load(O)[-4:][::-1]]
    def stats(self):
        return {"revenue": sum(self.sales_by_product().values()), "orders": len(self.load(O)),
                "products": len(self.load(P)), "low_stock": len(self.low_stock())}
