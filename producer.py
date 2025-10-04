import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

channel.queue_declare(queue='Mensaje')

channel.basic_publish(exchange='',
                        routing_key='Mensaje',
                        body='Profe, póngame 5 por fa')
print("Sent 'Profe, póngame 5 por fa'")

connection.close()
