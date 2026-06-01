# Binance Futures Testnet Trading Bot

A simplified Python CLI trading bot to place Market and Limit orders on the Binance Futures Testnet (USDT-M). Built using direct REST API calls and standard libraries for complete control over request signing and logging.

## Features
* **Place Orders:** Supports both `MARKET` and `LIMIT` orders.
* **Side:** Supports `BUY` (Long) and `SELL` (Short).
* **Validation:** Robust CLI input validation.
* **Security:** API keys are managed safely via `.env`.
* **Logging:** All API requests, responses, and errors are logged to `trading_bot.log`.

## Setup Instructions

1. **Clone the repository or extract the zip folder:**
   ```bash
   git clone <your-repo-link>
   cd trading_bot