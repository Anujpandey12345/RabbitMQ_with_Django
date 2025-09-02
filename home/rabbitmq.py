import pika
import json


def publish_message(email, message):
    params = pika.URLParameters('amqps://pqxqhdat:EZjGFuqTkBYmo7N02DYjXssL9HR4Q-9X@gorilla.lmq.cloudamqp.com/pqxqhdat')
    connection = pika.BlockingConnection(params)
    channel = connection.channel()
    channel.queue_declare("my_queue")
    data = {
        "email" : email,
        "message" : message
    }
    channel.basic_publish(exchange="",
                          routing_key="my_queue",
                          body=json.dumps(data)
                          )
    connection.close()
    print(f"Send message to {email}")