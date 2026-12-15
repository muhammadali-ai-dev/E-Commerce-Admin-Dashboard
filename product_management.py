import json, os
class Store:
    def load(self, f):
        return json.load(open(f)) if os.path.exists(f) else []
    def save(self, f, data):
        json.dump(data, open(f, "w"), indent=2)
    def add_product(self, name, price, stock):
        items = self.load("products.json")
        items.append({"name": name, "price": price, "stock": stock})
        self.save("products.json", items)
    def update_product(self, i, name, price, stock):
        items = self.load("products.json")
        if not 0 <= i < len(items):
            return False
        items[i] = {"name": name, "price": price, "stock": stock}
        self.save("products.json", items)
        return True
    def delete_product(self, i):
        items = self.load("products.json")
        if not 0 <= i < len(items):
            return False
        items.pop(i)
        self.save("products.json", items)
        return True
    def place_order(self, i, customer, quantity):
        items = self.load("products.json")
        if items[i]["stock"] < quantity:
            return False
        items[i]["stock"] -= quantity          
        orders = self.load("orders.json")
        orders.append({"customer": customer, "product": items[i]["name"], "quantity": quantity})
        self.save("products.json", items)
        self.save("orders.json", orders)
        return True
if __name__ == "__main__":
    s = Store()
    s.add_product("Shirt", 20, 10)
    print(s.place_order(0, "Ali", 3))    
    print(s.place_order(0, "Hashim", 20))  
    print(s.load("products.json"))
    print(s.update_product(0, "Shirt", 25, 15))   
    print(s.load("products.json"))                
    print(s.delete_product(0))                    
    print(s.delete_product(5))                    
    print(s.load("products.json"))                
