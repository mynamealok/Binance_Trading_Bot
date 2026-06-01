def validate_inputs(symbol, side, order_type, qty, price):
    if not symbol.isalnum():
        raise ValueError("Symbol must be alphanumeric (e.g., BTCUSDT).")
    if qty <= 0:
        raise ValueError("Quantity must be greater than zero.")

    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is strictly required for LIMIT orders.")
        if price <= 0:
            raise ValueError("Price must be greater than zero.")

    if order_type == "MARKET" and price is not None:
        raise ValueError("Price should NOT be provided for MARKET orders.")