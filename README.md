# Metasa Price Calculator

A simple Python tool that converts a product price from **CNY (Chinese Yuan)** to **BDT (Bangladeshi Taka)** for Metasa, a China to Bangladesh pre-order business.

## What It Calculates
- Final customer price in BDT
- Advance payment due now
- Remaining amount due later

It takes into account the product price, quantity, shipping cost, CNY-to-BDT exchange rate, profit margin, and advance payment percentage.

## How to Run
```bash
python calculator.py
```

Then enter the values when asked.

## Example
- Product price: 100 CNY
- Quantity: 1
- Shipping: 0 BDT
- Rate: 1 CNY = 18.57 BDT
- Margin: 20%
- Advance: 50%

Result: Final price ≈ 2,228 BDT, advance ≈ 1,114 BDT, remaining ≈ 1,114 BDT.

## Built With
- Python

## Why I Built This
Quoting prices to customers manually takes time and can cause mistakes. This calculator makes the process fast and consistent. It is my first GitHub project as a Computer Science student learning programming.
