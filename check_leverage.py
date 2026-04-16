import os
from dotenv import load_dotenv
load_dotenv()
from bot.client import get_binance_client

try:
    client = get_binance_client()
    info = client.futures_position_information()
    for pos in info:
        if pos['symbol'] == 'BTCUSDT':
            print(f"BTCUSDT Leverage is: {pos['leverage']}")
            
    # Let's attempt a MARKET BUY of 0.001 again
    print("\nAttempting MARKET BUY of 0.001 BTCUSDT...")
    res = client.futures_create_order(
        symbol='BTCUSDT', 
        side='BUY', 
        type='MARKET', 
        quantity=0.001
    )
    print("Success:", res)
except Exception as e:
    print(f"Error: {e}")
