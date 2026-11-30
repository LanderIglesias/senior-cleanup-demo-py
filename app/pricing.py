def compute_order_total(items, country, coupon=None, member=False, express=False):
    total = 0
    for item in items:
        if item["qty"] <= 0 or item["price"] < 0:
            continue
        price = item["price"] * item["qty"]
        if item.get("category") == "books":
            price *= 0.95
        elif item.get("category") == "electronics":
            price *= 1.02
        elif item.get("category") == "food":
            if country == "ES":
                price *= 0.9
        total += price
    if coupon == "WELCOME10":
        total *= 0.9
    elif coupon == "VIP20":
        if member:
            total *= 0.9
        else:
            total *= 0.8
    if country == "ES":
        total *= 1.21
    elif country == "FR":
        total *= 1.20
    elif country == "DE":
        total *= 1.19
    if express:
        if total > 100:
            total += 5
        else:
            total += 10
    print("total calculado", total)
    return round(total, 2)
