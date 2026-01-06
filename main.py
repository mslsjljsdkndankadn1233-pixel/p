import tweepy
import requests
import time
import os

client = tweepy.Client(consumer_key=os.getenv('API_KEY'),
                       consumer_secret=os.getenv('API_SECRET'),
                       access_token=os.getenv('ACCESS_TOKEN'),
                       access_token_secret=os.getenv('ACCESS_TOKEN_SECRET'))

WDOG_CA = "GYKmdfcUmZVrqfcH1g579BGjuzSRijj3LBuwv79rpump"
UMBRAL = 100
visto = set()

print("🤖 wDOG Bot LIVE")
while True:
    try:
        r = requests.get(
            f"https://api.dexscreener.com/latest/dex/tokens/{WDOG_CA}").json()
        for pair in r['pairs'][:2]:
            for trade in pair.get('trades', [])[-10:]:
                tx = trade.get('txHash')
                if tx in visto: continue
                usd = float(trade.get('usdValue', 0))
                if usd > UMBRAL and 'buy' in trade.get('side', '').lower():
                    tweet = f"🚨 wDOG BUY >${usd:.0f}!\nTx: https://solscan.io/tx/{tx}\n#Solana"
                    client.create_tweet(text=tweet)
                    visto.add(tx)
                    print(f"Tweet: ${usd}")
        time.sleep(20)
    except Exception as e:
        print(e)
        time.sleep(60)
