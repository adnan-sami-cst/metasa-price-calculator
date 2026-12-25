"""Metasa Price Calculator

Convert a product price from CNY (Chinese Yuan) to BDT (Bangladeshi Taka)
with shipping cost, profit margin, and advance payment calculation.
"""


def calculate_price(price_cny, quantity, shipping_bdt, rate, margin_percent, advance_percent):
    product_cost_bdt = price_cny * quantity * rate
    subtotal_bdt = product_cost_bdt + shipping_bdt
    final_price_bdt = subtotal_bdt * (1 + margin_percent / 100)
    advance_bdt = final_price_bdt * advance_percent / 100
    remaining_bdt = final_price_bdt - advance_bdt
    return final_price_bdt, advance_bdt, remaining_bdt


def main():
    print("=== Metasa Price Calculator ===")
    price_cny = float(input("Product price (CNY): "))
    quantity = int(input("Quantity: "))
    shipping_bdt = float(input("Shipping cost (BDT): "))
    rate = float(input("CNY to BDT rate: "))
    margin_percent = float(input("Margin (%): "))
    advance_percent = float(input("Advance payment (%): "))

    final_price, advance, remaining = calculate_price(
        price_cny, quantity, shipping_bdt, rate, margin_percent, advance_percent
    )

    print(f"\nFinal price: {final_price:,.0f} BDT")
    print(f"Advance due now: {advance:,.0f} BDT")
    print(f"Remaining due: {remaining:,.0f} BDT")


if __name__ == "__main__":
    main()
