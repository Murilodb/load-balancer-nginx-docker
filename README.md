# Docker + Nginx Load Balancer Lab

Projeto simples para estudo de conceitos de **CloudOps**, **containers** e **balanceamento de carga**.

<img width="851" height="784" alt="image" src="https://github.com/user-attachments/assets/6e309949-5b66-4389-8eba-4b89555bf091" />


O objetivo é simular uma arquitetura comum em ambientes de produção:

* múltiplas instâncias de uma aplicação
* um **reverse proxy / load balancer**
* containers gerenciados com Docker Compose

Stack utilizada:

* Docker
* Docker Compose
* Nginx
* Python (Streamlit)

Este projeto é focado mais em **infraestrutura** do que em desenvolvimento de aplicação.

---

# Arquitetura

A arquitetura do sistema é simples e muito comum em ambientes cloud.

```
Browser
   │
   ▼
Nginx (Load Balancer)
   │
   ├── Streamlit container 1
   ├── Streamlit container 2
   └── Streamlit container 3
```

Fluxo da requisição:

1. Usuário acessa o navegador
2. Requisição chega no **Nginx**
3. O Nginx atua como **reverse proxy**
4. A requisição é enviada para um dos containers da aplicação

Isso simula como aplicações escalam horizontalmente em ambientes cloud.

---

# Estrutura do Projeto

```
load-balancer-lab
│
├── docker-compose.yml
├── README.md
│
├── src
│   ├── Dockerfile
│   └── app.py
│
└── nginx
    ├── nginx.conf
    └── sites-enable
        └── default.conf
```

Descrição dos diretórios:

**src/**

* código da aplicação
* Dockerfile da aplicação

**nginx/**

* configuração do load balancer

**docker-compose.yml**

* orquestração dos containers

---

# Aplicação de Teste

A aplicação é uma interface simples feita com **Streamlit**.

Ela exibe o **hostname do container** que respondeu à requisição.

Isso permite visualizar o balanceamento de carga funcionando.

Exemplo de código:

```python
import streamlit as st
import socket

hostname = socket.gethostname()

st.title("Load Balancer Test")

st.write("Container que respondeu:")
st.code(hostname)
```

---

# Dockerfile da Aplicação

Arquivo: `src/Dockerfile`

```
FROM python:3.11-slim

WORKDIR /src

COPY ./src /src

RUN pip install streamlit

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.headless=true"]
```

Esse container:

* instala Python
* instala Streamlit
* executa a aplicação na porta **8501**

---

# Configuração do Nginx

O Nginx funciona como **reverse proxy** e **load balancer**.

Ele também precisa suportar **WebSockets**, pois o Streamlit utiliza essa tecnologia.

Exemplo simplificado:

```
upstream streamlit {
    server app:8501;
}

server {
    listen 80;

    location / {
        proxy_pass http://streamlit;

        proxy_http_version 1.1;

        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
    }
}
```

---

# Docker Compose

O Docker Compose sobe toda a arquitetura.

Exemplo simplificado:

```
services:

  app:
    build:
      context: .
      dockerfile: src/Dockerfile
    expose:
      - "8501"
    networks:
      - lb-net
    deploy:
      replicas: 3

  nginx:
    image: nginx:latest
    ports:
      - "8080:80"
    volumes:
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf
      - ./nginx/sites-enable:/etc/nginx/conf.d
    depends_on:
      - app
    networks:
      - lb-net

networks:
  lb-net:
    driver: bridge
```

Esse arquivo cria:

* **3 containers da aplicação**
* **1 container do Nginx**
* **1 rede compartilhada**

---

# Como Executar o Projeto

Clone o repositório:

```
git clone https://github.com/SEU-USUARIO/docker-nginx-loadbalancer-lab.git
```

Entre no diretório:

```
cd docker-nginx-loadbalancer-lab
```

Suba os containers:

```
docker compose up --build
```

---

# Como Testar o Load Balancer

Abra o navegador em:

```
http://localhost:8080
```

A página exibirá algo como:

```
Container que respondeu:

8c1f6b3a9c1
```

Atualize a página várias vezes.

Você deve ver **hostnames diferentes** aparecendo.

Exemplo:

```
8c1f6b3a9c1
f3c7a2b8d22
0c92c1f8eaa
```

Cada hostname representa **um container diferente**.

Isso demonstra que o **Nginx está distribuindo requisições entre múltiplas instâncias da aplicação**.

---

# Verificando Containers

Para visualizar os containers rodando:

```
docker ps
```

Você deverá ver algo como:

```
streamlit-app-1
streamlit-app-2
streamlit-app-3
nginx-lb
```

---

# Parar o Ambiente

Para derrubar o ambiente:

```
docker compose down
```

---

# Conceitos Praticados

Este laboratório demonstra conceitos importantes de infraestrutura moderna:

* containers
* reverse proxy
* load balancing
* redes Docker
* escalabilidade horizontal
* proxy WebSocket

Esses conceitos são comuns em arquiteturas de microserviços e ambientes cloud.
