from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'newsapi.topic',                     # Topic to subscribe to
    bootstrap_servers=['localhost:9092'],
    group_id='my-group',            # Consumer group for offset tracking
    auto_offset_reset='earliest',   # Read from the start if no offset exists
    value_deserializer=lambda x: json.loads(x.decode('utf-8')) # Decode JSON
)

# Infinite loop to process messages
print('try====')
try:
    for message in consumer:
        print('============================')
        print(f"Key: {message.key}, Value: {message.value}")
finally:
    consumer.close()
