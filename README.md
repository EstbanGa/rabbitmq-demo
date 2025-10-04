# Demo RabbitMQ con Python

Este proyecto muestra un ejemplo sencillo de cómo funciona **RabbitMQ** en una arquitectura de microservicios usando **Python**.  

Tenemos dos scripts:  
- `producer.py` → envía mensajes a una cola.  
- `consumer.py` → escucha la cola y recibe los mensajes.  

---

## Requisitos
- **Docker Desktop** instalado y corriendo  
- **Python 3.10+**  
- Librería **pika**  

Instalar `pika`:
```bash
pip install pika
```

---

## Levantar RabbitMQ en Docker
```
docker run -d --name rabbitmq -p 5672:5672 -p 15672:15672 rabbitmq:3-management
```

Esto descarga y levanta RabbitMQ con el panel web en:
```
http://localhost:15672
```
Usuario: guest
Contraseña: guest

---

## Iniciar el consumidor

En la carpeta del proyecto, abre una terminal y corre:
```bash
python consumer.py
```
Quedará esperando mensajes.

---

## Enviar un mensaje con el productor
En otra terminal:
```bash
python producer.py
```

Se verá algo así en la terminal del consumidor:
Received Profe, póngame 5 por fa
