# Trading Bot - Binance Futures Testnet

A Python CLI application to place orders on Binance Futures Testnet (USDT-M). Supports Market, Limit, and Stop-Limit orders with comprehensive logging and input validation.

## Features

- ✅ Place **Market** and **Limit** orders
- ✅ Support for **Stop-Limit** orders (bonus)
- ✅ BUY/SELL order support
- ✅ Input validation with detailed error messages
- ✅ Structured logging to file
- ✅ Exception handling for API and network errors
- ✅ Clean CLI with emoji-based feedback
- ✅ Modular, reusable code structure

## Requirements Met

| Requirement | Status |
|------------|--------|
| Language: Python 3.x | ✅ |
| Market & Limit orders | ✅ |
| BUY/SELL support | ✅ |
| CLI input validation | ✅ |
| Structured code (client/orders/validators) | ✅ |
| Logging to file | ✅ |
| Exception handling | ✅ |
| Clear output display | ✅ |
| Stop-Limit orders (bonus) | ✅ |
| Enhanced CLI UX (bonus) | ✅ |

## Setup

### Prerequisites
- Python 3.7+
- Binance Futures Testnet account ([Register here](https://testnet.binancefuture.com))
- API credentials (API Key & Secret)

### Installation

1. **Clone or extract the project**
   ```bash
   cd trading_bot
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   # source venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create `.env` file** in the root directory with your Binance API credentials:
   ```
   API_KEY=your_binance_testnet_api_key
   API_SECRET=your_binance_testnet_api_secret
   ```

   **How to get credentials:**
   - Log in to [Binance Futures Testnet](https://testnet.binancefuture.com)
   - Account → API Management
   - Create new API key

---

## Usage

### Basic Commands

#### Place a Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.1


#### Place a Limit Order

python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.1 --price 30000


#### Place a Stop-Limit Order
python cli.py --symbol BTCUSDT --side SELL --type STOP_LIMIT --quantity 0.1 --price 35000 --stop_price 35500


### Example Output

**Successful Market Order:**

📝 Logging to: logs/2026-04-16_10-30-15.log

📌 Order Request:
{'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.1, 'price': None, 'stop_price': None}

✅ Order Success:
{'orderId': 8389765432101, 'status': 'FILLED', 'executedQty': '0.1', 'avgPrice': '45000.00'}


**Error Example:**

❌ Error: Side must be BUY or SELL


### Key Files

**`bot/client.py`** - Binance API wrapper
- Loads credentials from `.env`
- Initializes testnet client
- Handles connection setup

**`bot/orders.py`** - Order placement logic
- Supports MARKET, LIMIT, STOP_LIMIT types
- Handles API calls with error catching
- Returns order response to CLI

**`bot/validators.py`** - Input validation
- Validates symbol, side, order type
- Checks required parameters per order type
- Provides detailed error messages

**`bot/logging_config.py`** - Logging setup
- Creates timestamped log files in `logs/` directory
- Logs API requests, responses, and errors
- Format: `[timestamp] logger - level - message`

**`cli.py`** - CLI interface
- Parses command-line arguments
- Calls validation, client initialization, and order placement
- Displays formatted output to user

---

## Logging

Logs are automatically saved to the `logs/` directory with timestamp-based filenames.

### Log Format

[2026-04-16 10:30:15,123] root - INFO - Validating inputs: symbol=BTCUSDT, side=BUY, type=MARKET, qty=0.1...
[2026-04-16 10:30:15,456] root - INFO - Input validation successful
[2026-04-16 10:30:16,789] root - INFO - Order Response: {'orderId': 12345, 'status': 'FILLED', 'executedQty': '0.1'...}
[2026-04-16 10:30:16,901] root - INFO - Placing MARKET order | BUY | BTCUSDT | Qty: 0.1...


### Log Locations
- File: `logs/YYYY-MM-DD_HH-MM-SS.log`
- Console: Yes (for error messages)

**Example error for invalid input:**
```bash
$ python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity -1
❌ Error: Quantity must be positive
```


## Error Handling

The application handles:

| Error Type | Handling |
|-----------|----------|
| Invalid input | Validation error with helpful message |
| Missing API credentials | Clear error message + setup instructions |
| Network/connection issues | Exception caught and logged |
| API errors (invalid symbol, insufficient balance, etc.) | Binance error relayed to user |
| Malformed orders | Validation prevents malformed requests |

---

## Assumptions

- ✓ Uses **Binance Futures Testnet** (not production)
- ✓ Base URL: `https://testnet.binancefuture.com`
- ✓ All credentials loaded from `.env` file
- ✓ User has sufficient testnet balance for orders
- ✓ Network connection is available
- ✓ Trading pairs exist on Binance Futures (e.g., BTCUSDT)
- ✓ Price and quantity values are valid for the selected pair
- ✓ Minimum order size/notional requirements are met

---

## Dependencies

See `requirements.txt`:

python-binance==1.0.17    # Binance API client library
python-dotenv==0.21.0     # Environment variable loader

**Install with:**
```bash
pip install -r requirements.txt
```


## Testing Checklist

Before submitting, test these scenarios:

### ✅ Market Orders
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.1
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.05
```

### ✅ Limit Orders
```bash
python cli.py --symbol ETHUSDT --side BUY --type LIMIT --quantity 1 --price 1800
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.5 --price 2000
```

### ✅ Stop-Limit Orders
```bash
python cli.py --symbol BTCUSDT --side SELL --type STOP_LIMIT --quantity 0.1 --price 45000 --stop_price 44500
```

### ✅ Error Cases
```bash
python cli.py --symbol BTCUSDT --side INVALID --type MARKET --quantity 0.1  # Invalid side
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.1        # Missing price
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity -1        # Negative quantity
```

---

## Bonus Features Implemented

✅ **Stop-Limit Orders**
- Full support for Stop-Limit order type
- Requires both `--price` and `--stop_price` parameters

✅ **Enhanced CLI UX**
- Emoji feedback: 📝 (logging), 📌 (request), ✅ (success), ❌ (error)
- Formatted output with order details
- Clear validation error messages

---

## Architecture

---

## Performance Notes

- Orders are placed synchronously (wait for API response)
- Logs are written to disk immediately
- Validation happens before API call (faster feedback)
- Single-threaded design (sufficient for CLI usage)

---

## Future Improvements

- [ ] Async order placement for batch operations
- [ ] Order status tracking API
- [ ] Position monitoring
- [ ] Portfolio dashboard
- [ ] Webhook support for automated trading
- [ ] Database for order history

---

## License

Application Task Submission - Python Developer (Trading Bot)

---

## Support

For issues or questions:
1. Check the **Troubleshooting** section above
2. Review `.env` file configuration
3. Check log files in `logs/` directory for detailed error messages
4. Verify Binance Futures Testnet credentials and balance

---

**Last Updated:** April 16, 2026  
**Status:** Ready for submission
