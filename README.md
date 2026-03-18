# Binance Futures Testnet Trading Bot

This is a simple Python trading bot that places MARKET and LIMIT orders on Binance Futures Testnet.

## Setup

Install dependencies:

pip install -r requirements.txt

## Run Market Order

py cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

## Run Limit Order

py cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000

## Features

- Supports BUY and SELL orders
- Supports MARKET and LIMIT order types
- CLI input using argparse
- Logging to trading_bot.log