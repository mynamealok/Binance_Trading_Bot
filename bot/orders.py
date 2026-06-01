from .client import BinanceFuturesClient


def place_order(client: BinanceFuturesClient, symbol, side, order_type, quantity, price=None):
    endpoint = "/fapi/v1/order"

    params = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": quantity
    }

    if order_type.upper() == "LIMIT":
        params["timeInForce"] = "GTC"  # Good Till Canceled
        params["price"] = price

    return client.post(endpoint, params)