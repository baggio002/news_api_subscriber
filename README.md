# News API subscriber

Please refer to https://newsapi.org/docs

This script is to mock a real time messages publisher.

## news-publisher.py

fectch data from NEWS API -> split the data to multiple single news -> send messages to Kafka MQ.

## news_api_consumer.py

a script to consume messages from Kafka message queue, just use for testing.
