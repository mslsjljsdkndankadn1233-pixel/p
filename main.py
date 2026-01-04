import tweepy
import os

# Get these from your Twitter Developer Dashboard
consumer_key = os.environ.get("TWITTER_CONSUMER_KEY")
consumer_secret = os.environ.get("TWITTER_CONSUMER_SECRET")
access_token = os.environ.get("TWITTER_ACCESS_TOKEN")
access_token_secret = os.environ.get("TWITTER_ACCESS_TOKEN_SECRET")
bearer_token = os.environ.get("TWITTER_BEARER_TOKEN")

def tweet_hello():
    try:
        # Create client for Twitter API v2
        client = tweepy.Client(
            bearer_token=bearer_token,
            consumer_key=consumer_key,
            consumer_secret=consumer_secret,
            access_token=access_token,
            access_token_secret=access_token_secret
        )

        # Create a tweet
        response = client.create_tweet(text="¡Hola mundo! Mi bot de Twitter está vivo. 🤖🚀")
        print(f"Tweet enviado con éxito! ID: {response.data['id']}")
    except Exception as e:
        print(f"Error al enviar el tweet: {e}")

if __name__ == "__main__":
    tweet_hello()
