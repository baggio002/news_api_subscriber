from newsapi import NewsApiClient
import json
from kafka import KafkaProducer

# Init
newsapi = NewsApiClient(api_key='<API KEY>')

all_articles = newsapi.get_everything(q='football OR 足球 OR soccer',
                                      # sources='bbc-news,the-verge',
                                      # domains='bbc.co.uk,techcrunch.com',
                                      from_param='2026-05-19',
                                      to='2026-05-20',
                                      # language='en',
                                      sort_by='relevancy',
                                      #page=2
                                      )

# /v2/top-headlines/sources
sources = newsapi.get_sources()
producer = KafkaProducer(bootstrap_servers=['localhost:9092'])

def sendMessage(message):
    producer.send('newsapi.topic', message)
    producer.flush()

for article in all_articles['articles']:
    sendMessage(json.dumps(article).encode('utf-8'))
