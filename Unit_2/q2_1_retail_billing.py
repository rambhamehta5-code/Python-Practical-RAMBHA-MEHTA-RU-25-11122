# Name: Rambha Mehta
# Roll Number: RU-25-11122
# Unit: Unit 2
# Question Number: Q2.1 - Modular Retail Inventory & Billing System

import datetime
import billing_utils

inventory = {
    "P101": {"name": "Laptop Stand", "price": 1200, "stock": 10, "category": "Accessories"},
    "P102": {"name": "Wireless Mouse", "price": 650, "stock": 15, "category": "Electronics"},
    "P103": {"name": "Mechanical Keyboard", "price": 2500, "stock": 8, "category": "Electronics"},
    "P104": {"name": "Python Handbook", "price": 500, "stock": 20, "category": "Books"},
    "P105": {"name": "USB-C Hub", "price": 1500, "stock": 12, "category": "Accessories"},
}

promo_categories = {"Electronics", "Books"}

def display_inventory():
    print("\n--- Store Inventory ---")
    for code, item in inventory.items():
        print(f"{code}: {item['name']} | Price: Rs.{item['price']} | Stock: {item['stock']} | Category: {item['category']}")

def main():
    cart = []
    purchased_categories = set()

    while True:
        display_inventory()
        code = input("\nEnter product code to add to cart (or 'done' to checkout): ").strip().upper()
        if code == "DONE":
            break
        if code not in inventory:
            print("Invalid product code.")
            continue

        qty = int(input(f"Enter quantity for {inventory[code]['name']}: "))
        if qty <= 0 or qty > inventory[code]["stock"]:
            print("Invalid or insufficient stock.")
            continue

        inventory[code]["stock"] -= qty
        item = inventory[code]
        cart.append({"code": code, "name": item["name"], "qty": qty, "price": item["price"], "total": qty * item["price"]})
        purchased_categories.add(item["category"])
        print(f"Added {qty} x {item['name']} to cart.")

    if not cart:
        print("Cart is empty. Exiting.")
        return

    subtotal = sum(entry["total"] for entry in cart)
    discount, taxable, gst, final_total = billing_utils.compute_final_total(subtotal)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("\n" + "=" * 45)
    print("           RETAIL TAX INVOICE")
    print(f"Date & Time: {timestamp}")
    print("=" * 45)
    for entry in cart:
        print(f"{entry['name']:<22} x{entry['qty']:<3} Rs.{entry['total']:>8.2f}")
    print("-" * 45)
    print(f"Subtotal:              Rs.{subtotal:>8.2f}")
    print(f"Discount:             -Rs.{discount:>8.2f}")
    print(f"Taxable Amount:        Rs.{taxable:>8.2f}")
    print(f"GST (18%):             Rs.{gst:>8.2f}")
    print(f"Final Payable Total:   Rs.{final_total:>8.2f}")
    print("=" * 45)
    print(f"Unique Categories Bought: {purchased_categories}")
    print(f"Promo Categories Matched: {purchased_categories & promo_categories}")
    print(f"Promo Categories Missed:  {promo_categories - purchased_categories}")

if __name__ == "__main__":
    main()
