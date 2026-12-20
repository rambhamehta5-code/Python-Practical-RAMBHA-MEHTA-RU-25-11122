# Name: Rambha Mehta
# Roll Number: RU-25-11122
# Unit: Unit 2
# Question Number: Q2.1 - Modular Retail Inventory & Billing System (Helper Module)

import math

GST_RATE = 0.18

def calculate_discount(subtotal):
    if subtotal >= 5000:
        return round(subtotal * 0.15, 2)
    elif subtotal >= 2000:
        return round(subtotal * 0.10, 2)
    elif subtotal >= 1000:
        return round(subtotal * 0.05, 2)
    return 0.0

def calculate_gst(amount):
    return round(amount * GST_RATE, 2)

def compute_final_total(subtotal):
    discount = calculate_discount(subtotal)
    taxable_amount = subtotal - discount
    gst = calculate_gst(taxable_amount)
    final_total = math.ceil(taxable_amount + gst)
    return discount, taxable_amount, gst, final_total
