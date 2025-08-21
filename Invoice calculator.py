# Swastika Ghimire
# CIS261011VA001-1256-001
# Week 6 - Invoice Line-Item Calculator
# August 18, 2025
#
# Description:
#   A simple console-based Invoice Line-Item Calculator.
#   - Prompts for a tax rate (percent).
#   - Allows entering multiple line items: description, quantity, unit price.
#   - Prints a neatly formatted invoice with subtotal, tax, and grand total.
#   - Validates inputs and rounds currency to 2 decimal places.
#
# How to run:
#   python "Invoice calculator.py"

from decimal import Decimal, ROUND_HALF_UP, InvalidOperation

def money(value: Decimal) -> Decimal:
    """Round a Decimal to 2 places using HALF_UP (like typical receipts)."""
    return value.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

def as_currency(value: Decimal) -> str:
    """Format a Decimal as currency with two decimals."""
    return f"${money(value):,.2f}"

def prompt_decimal(prompt_text: str, allow_zero: bool = False) -> Decimal:
    """Prompt the user for a positive Decimal (or zero if allow_zero=True)."""
    while True:
        raw = input(prompt_text).strip()
        try:
            val = Decimal(raw)
        except (InvalidOperation, ValueError):
            print("  Invalid number. Please try again.")
            continue

        if allow_zero and val == 0:
            return money(val)
        if val > 0:
            return money(val)
        print("  Please enter a value greater than 0." if not allow_zero else "  Please enter 0 or greater.")

def prompt_int(prompt_text: str) -> int:
    """Prompt the user for a positive integer."""
    while True:
        raw = input(prompt_text).strip()
        if not raw.isdigit():
            print("  Invalid number. Please enter a whole number greater than 0.")
            continue
        val = int(raw)
        if val > 0:
            return val
        print("  Please enter a whole number greater than 0.")

def prompt_yes_no(prompt_text: str) -> bool:
    """Return True for yes, False for no."""
    while True:
        ans = input(prompt_text).strip().lower()
        if ans in ("y", "yes"):
            return True
        if ans in ("n", "no"):
            return False
        print("  Please enter 'y' or 'n'.")

def print_divider(char: str = "-", width: int = 60):
    print(char * width)

def print_invoice(items, tax_rate_pct: Decimal):
    """Print a formatted invoice for the given items and tax rate."""
    print()  # spacing
    print_divider("=")
    print("INVOICE")
    print_divider("=")

    # Header
    print(f"{'#':<3} {'Description':<30} {'Qty':>5} {'Unit':>10} {'Line Total':>12}")
    print_divider()

    subtotal = Decimal('0.00')
    for idx, item in enumerate(items, start=1):
        line_total = money(Decimal(item['qty']) * item['unit_price'])
        subtotal += line_total
        print(f"{idx:<3} {item['desc']:<30.30} {item['qty']:>5} {as_currency(item['unit_price']):>10} {as_currency(line_total):>12}")

    print_divider()

    tax_amount = money(subtotal * tax_rate_pct / Decimal('100'))
    grand_total = money(subtotal + tax_amount)

    # Totals block
    label_width = 15
    print(f"{'Subtotal:':>{label_width}} {as_currency(subtotal):>12}")
    print(f"{'Tax (' + str(tax_rate_pct) + '%):':>{label_width}} {as_currency(tax_amount):>12}")
    print(f"{'Grand Total:':>{label_width}} {as_currency(grand_total):>12}")
    print_divider("=")

def main():
    print("Welcome to the Invoice Line-Item Calculator\n")
    # Tax rate once for the whole invoice
    tax_rate_pct = prompt_decimal("Enter tax rate (%) [e.g., 6]: ", allow_zero=True)

    items = []
    i = 1
    while True:
        print(f"\n--- Add Line Item #{i} ---")
        desc = input("Description: ").strip()
        while not desc:
            print("  Description cannot be empty.")
            desc = input("Description: ").strip()

        qty = prompt_int("Quantity: ")
        unit_price = prompt_decimal("Unit price: ")

        items.append({
            'desc': desc,
            'qty': qty,
            'unit_price': unit_price
        })

        i += 1
        if not prompt_yes_no("Add another item? (y/n): "):
            break

    if not items:
        print("\nNo items entered. Nothing to invoice.")
        return

    print_invoice(items, tax_rate_pct)

if __name__ == "__main__":
    main()
