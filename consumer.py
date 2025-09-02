import pika
import json


#Create  Our call Back function where we Pss some parameters also

def email_sender(message):
    message = json.loads(message)
    email = message.get('email')
    message = message.get('message')
    print(email, message)
def callback(ch, method, properties, body):
    message = body.decode()
    print(message)
    email_sender(message)


params = pika.URLParameters('amqps://pqxqhdat:EZjGFuqTkBYmo7N02DYjXssL9HR4Q-9X@gorilla.lmq.cloudamqp.com/pqxqhdat')
connection = pika.BlockingConnection(params)
channel = connection.channel()
channel.queue_declare("my_queue")
channel.basic_consume("my_queue", on_message_callback=callback, auto_ack=True)
print("Consumer is ready to consume the RabbitMQ")
channel.start_consuming()