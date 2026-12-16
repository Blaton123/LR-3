products = {
    "Ноутбук": {"price": 50000, "sold": 15},
    "Мышь": {"price": 1000, "sold": 45},
    "Клавиатура": {"price": 2500, "sold": 30},
    "Монитор": {"price": 30000, "sold": 8}
}
best_sold_item = None
max_sold = -1

for name, data in products.items():
    if data["sold"] > max_sold:
        max_sold = data["sold"]
        best_sold_item = name

print(f"Самый продаваемый товар: {best_sold_item} ({max_sold} шт.)")

total_revenue = 0
for name, data in products.items():
    total_revenue += data["price"] * data["sold"]

print(f"Общая выручка магазина: {total_revenue} руб.")

best_revenue_item = None
max_revenue = -1

for name, data in products.items():
    revenue = data["price"] * data["sold"]
    if revenue > max_revenue:
        max_revenue = revenue
        best_revenue_item = name

print(f"Товар с наибольшей выручкой: {best_revenue_item} ({max_revenue} руб.)")

