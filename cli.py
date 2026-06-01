import argparse
import os
from dotenv import load_dotenv
from bot.client import BinanceFuturesClient
from bot.orders import place_order
from bot.validators import validate_inputs


def main():
    parser = argparse.ArgumentParser(description="🚀 Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order side (BUY or SELL)")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"], help="Order type")
    parser.add_argument("--qty", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Order price (only required for LIMIT)")

    args = parser.parse_args()

    # 1. Validation
    try:
        validate_inputs(args.symbol, args.side, args.type, args.qty, args.price)
    except ValueError as e:
        print(f"\n Input Validation Error: {e}")
        return

    # 2. Load API Keys
    load_dotenv(override=True)
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    print(f"DEBUG: Loaded API Key starts with -> {api_key[:5]}... and ends with -> {api_key[-5:]}")
    print(f"DEBUG: Length of API Key -> {len(api_key)}")

    if not api_key or not api_secret:
        print("\n Error: API credentials not found. Please setup the .env file.")
        return

    client = BinanceFuturesClient(api_key, api_secret)

    # 3. Print Request Summary
    print("\n" + "=" * 30)
    print(" ORDER REQUEST SUMMARY")
    print("=" * 30)
    print(f"Symbol:   {args.symbol.upper()}")
    print(f"Side:     {args.side.upper()}")
    print(f"Type:     {args.type.upper()}")
    print(f"Quantity: {args.qty}")
    if args.type == "LIMIT":
        print(f"Price:    {args.price}")
    print("=" * 30 + "\n")

    # 4. Execute Order
    try:
        response = place_order(client, args.symbol, args.side, args.type, args.qty, args.price)

        print(" Order Placed Successfully!\n")
        print(" ORDER RESPONSE DETAILS")
        print("-" * 30)
        print(f"Order ID:      {response.get('orderId')}")
        print(f"Status:        {response.get('status')}")
        print(f"Executed Qty:  {response.get('executedQty')}")

        avg_price = response.get('avgPrice')
        if avg_price and float(avg_price) > 0:
            print(f"Avg Price:     {avg_price}")
        print("-" * 30 + "\n")

    except Exception as e:
        print(f" Order Placement Failed: {e}")
        print("Check 'trading_bot.log' for detailed API error information.\n")


if __name__ == "__main__":
    main()