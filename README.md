# Binance Futures Testnet Trading Bot (Python)

A CLI-based Python trading bot that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M) with proper validation, logging, and error handling.

---

## Features

- Binance Futures Testnet (USDT-M)
- MARKET and LIMIT orders
- BUY and SELL support
- CLI input via argparse
- Input validation
- Structured codebase
- File-based logging
- Exception handling

---

## Tech Stack

- Python 3.x
- python-binance
- argparse
- logging

---

## Setup Instructions

### 1️⃣ Clone Repository

git clone <your-repo-url>  
cd trading_bot  

---

### 2️⃣ Install Dependencies

pip install -r requirements.txt  

---

### 3️⃣ Create Binance Futures Testnet API Keys

Register on Binance Futures Testnet  
Generate API Key + Secret  

---

### 4️⃣ Set Environment Variables

Linux / Mac:

export BINANCE_API_KEY=your_api_key  
export BINANCE_SECRET_KEY=your_secret_key  

Windows PowerShell:

setx BINANCE_API_KEY "your_api_key"  
setx BINANCE_SECRET_KEY "your_secret_key"  

---

## Usage Examples

---

### ✅ MARKET Order Example

python cli.py \
--symbol BTCUSDT \
--side BUY \
--type MARKET \
--quantity 0.001  

---

### ✅ LIMIT Order Example

python cli.py \
--symbol BTCUSDT \
--side SELL \
--type LIMIT \
--quantity 0.001 \
--price 50000  

---

## Sample Output

Order Request:
{'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001}

Order Response:
Order ID: 12345678  
Status: FILLED  
Executed Qty: 0.001  
Avg Price: 64123.21  

Order Placed Successfully ✅

---

## Logging

All API requests, responses and errors are logged to:

trading_bot.log

Includes:
- MARKET order log
- LIMIT order log
- API error handling

---

## Assumptions

- User has active Futures Testnet account
- USDT-M futures trading enabled
- Sufficient test balance available

---

## Improvements (Future Scope)

- Stop-Limit orders
- Web dashboard
- Strategy automation
- Order book monitoring

---

## Author

Name: Siddharth  
Role: Python Developer Candidate  

