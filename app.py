import json

def load_fx_rates(file_path: str) -> dict:
    """Load FX rates from a JSON file and return a dictionary of source→PHP rates."""
    with open(file_path) as f:
        fx_data = json.load(f)["fx_rate"]
    return {item["source_currency"].upper(): item["rate"] for item in fx_data}


def validate_currency(currency: str, rate_dict: dict) -> None:
    """Raise an error if the currency does not exist in the rates."""
    if currency != "PHP" and currency not in rate_dict:
        raise ValueError(f"Currency '{currency}' not found in fx.json.")


def validate_amount(amount_str: str) -> float:
    """Validate and convert amount to float."""
    try:
        return float(amount_str)
    except ValueError:
        raise ValueError("Invalid amount. Please enter a valid number.")


def convert_currency(amount: float, from_curr: str, to_curr: str, rate_dict: dict) -> float:
    """Convert amount from one currency to another using PHP as base."""
    from_curr, to_curr = from_curr.upper(), to_curr.upper()

    # Validation
    validate_currency(from_curr, rate_dict)
    validate_currency(to_curr, rate_dict)

    # Source → PHP
    if to_curr == "PHP":
        return amount * rate_dict[from_curr]

    # PHP → Target
    if from_curr == "PHP":
        return amount / rate_dict[to_curr]

    # Source → Target (via PHP)
    amount_in_php = amount * rate_dict[from_curr]
    return amount_in_php / rate_dict[to_curr]


def main():
    """Main program entry."""
    rate_to_php = load_fx_rates("fx.json")

    print("=== Currency Converter ===\n")

    try:
        from_curr = input("Source Currency (e.g. USD): ").strip().upper()
        to_curr = input("Target Currency (e.g. JPY): ").strip().upper()
        amount_str = input("Amount in Source Currency: ").strip()

        amount = validate_amount(amount_str)
        result = convert_currency(amount, from_curr, to_curr, rate_to_php)

        print(f"\nConverted Amount: {result:.2f} {to_curr}")

    except ValueError as e:
        print(f"\nError: {e}")
    except Exception as e:
        print(f"\nUnexpected error: {e}")


if __name__ == "__main__":
    main()
