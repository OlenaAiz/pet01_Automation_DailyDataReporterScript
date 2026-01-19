def extract_rates(data: dict, currencies=None) -> dict:
    if not data:
        return {}

    if currencies is None:
        currencies = ["EUR", "USD", "PLN"]

    rates = data.get("rates", {})
    return {cur: rates.get(cur) for cur in currencies}
