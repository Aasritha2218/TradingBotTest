# Binance Futures Testnet Trading Bot

This is a simplified CLI trading bot that interacts with the Binance Futures Testnet (USDT-M) using the `python-binance` library.

## Setup Steps

1. **Prerequisites**: Ensure you have Python 3.8+ installed.
2. **Virtual Environment** (Optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
   ```
3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Environment Variables**:
   - Copy `.env.example` to `.env`
   - Fill in your `BINANCE_TESTNET_API_KEY` and `BINANCE_TESTNET_API_SECRET`.
   - Register for Testnet API keys here: [Binance Futures Testnet](https://testnet.binancefuture.com/)

## How to Run Examples

The bot uses a command-line interface powered by `click` and features an enhanced user experience with `rich`.

### Example 1: Place a MARKET Order
Places an order to buy 0.01 BTCUSDT at the current market price.
```bash
python -m bot.cli --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.01
```

### Example 2: Place a LIMIT Order
Places a Limit order to sell 0.01 BTCUSDT when the price reaches $65,000.
```bash
python -m bot.cli --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.01 --price 65000
```

### Example 3: Place a STOP_MARKET Order (Bonus)
Places a Stop-Market order to sell 0.01 BTCUSDT if the price drops to $60,000.
```bash
python -m bot.cli --symbol BTCUSDT --side SELL --order-type STOP_MARKET --quantity 0.01 --price 60000
```

*Note: If you omit any required parameters, the CLI will interactively prompt you for them!*

## Deliverable Logs
Logging is automatically configured to write API interactions, requests, and responses to `bot.log` in the directory from which the script is executed.

To generate the required log files for the deliverable:
1. Run a MARKET order example.
2. Run a LIMIT order example.
3. Check the produced `bot.log` file. This log file contains all detailed data as required.

## Assumptions Made
1. **Time in Force**: Limit orders are assumed to be "Good Till Canceled" (`GTC`).
2. **Stop Market Price Parameter**: The `price` parameter is mapped to `stopPrice` in the API call for STOP_MARKET orders.
3. **API Keys**: It is assumed the user running this application has valid testnet keys. Mainnet keys will fail due to `testnet=True` flag in the configuration.
4. **Currency**: All transactions are assumed USDT-Margined.
