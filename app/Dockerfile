FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

CMD ["python", "app.py"]

//para criar a imagem
sudo docker build -t pedidorapido-web ./app

//para criar a rede
sudo docker network create -d overlay pedido-net

//para criar o serviço
sudo docker service create --name pedidorapido-web --network pedido-net --replicas 5 pedidorapido-web:latest

//para verificar os serviços
sudo docker service ls

//para verificar os logs
sudo docker service logs pedidorapido-web

//para verificar os containers
sudo docker ps

//para verificar a rede
sudo docker network inspect pedido-net

//ver no navegador
http://192.168.0.110
