import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

channel.queue_declare(queue='Mensaje')

def callback(ch, method, properties, body):
    print(f" Received {body.decode()}")

channel.basic_consume(queue='Mensaje',
                        on_message_callback=callback,
                        auto_ack=True)

print(' Esperando mensajes...')
channel.start_consuming()
