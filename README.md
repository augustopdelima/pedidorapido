# Pedido Rápido 

## Estrutura do Projeto

```text
pedidorapido/
├── docker-stack.yml
├── app/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
└── nginx/
    └── nginx.conf
```

## Inicializando o Docker Swarm

Caso o Swarm ainda não esteja inicializado:

```bash
docker swarm init --advertise-addr <IP_DA_MAQUINA>
```

Verificar o cluster:

```bash
docker node ls
```

---

## Construindo a Imagem

Na raiz do projeto:

```bash
docker build -t pedidorapido-web ./app
```

Verificar:

```bash
docker images
```
---

## Execução

Foi utilizado Docker Stack porque ele permite definir toda a infraestrutura da aplicação em um único arquivo YAML.

Em vez de executar diversos comandos manualmente para criar redes, serviços e configurações, toda a arquitetura fica documentada e versionada no arquivo docker-stack.yml.

Executar:

```bash
docker stack deploy -c docker-stack.yml pedidorapido
```

Verificar serviços:

```bash
docker stack services pedidorapido
```

ou

```bash
docker service ls
```

---

## Acessando a Aplicação

Abrir no navegador:

```text
http://localhost
```

ou

```text
http://<IP_DA_MAQUINA>
```


---

## Encerrando o Ambiente

Remover a stack:

```bash
docker stack rm pedidorapido
```

Opcionalmente sair do Swarm:

```bash
docker swarm leave --force

