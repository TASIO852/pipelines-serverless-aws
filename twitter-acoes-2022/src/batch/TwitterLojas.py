import os
import tweepy
import boto3

from dotenv import load_dotenv
load_dotenv()  # lê o .env da raiz do projeto

def lambda_handler(event, context):
    credentials = {
        'consumer_key': os.getenv("TWITTER_CONSUMER_KEY"),
        'consumer_secret': os.getenv("TWITTER_CONSUMER_SECRET"),
        'access_token': os.getenv("TWITTER_ACCESS_TOKEN"),
        'access_token_secret': os.getenv("TWITTER_ACCESS_TOKEN_SECRET"),
        'bearer_token': os.getenv("TWITTER_BEARER_TOKEN")
    }

    # Authentication
    client = tweepy.Client(bearer_token=credentials['bearer_token'])

    # Search for tweets
    query = 'Lojas Americanas -is:retweet'
    tweets = client.search_recent_tweets(query=query, max_results=100)

    # tweets legiveis
    tweet_texts = [tweet for tweet in tweets]

    # Acesso ao S3
    s3 = boto3.client("s3")

    # Nome do bucket S3
    bucket_name = "my-tweet-data"

    # Nome do arquivo S3
    file_name = "tweets.txt"

    # Escrita dos dados do Twitter no S3
    s3.put_object(Bucket=bucket_name, Key=file_name,
                  Body="\n".join(tweet_texts))

    return "Twitter data written to S3"
