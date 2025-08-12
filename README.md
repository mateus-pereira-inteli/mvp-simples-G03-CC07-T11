# MVP Inicial da Aplicação
 
## Rotas
- Frontend:
  - GET `/events`
  - GET `/cart`
- API:
  - GET `/api/events/`
  - GET `/api/cart/`
  - POST `/api/cart/add` (sem body; adiciona item padrão ao carrinho em memória)

## Estrutura
```
project/
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── data.py
│   └── templates/
│       ├── events.html
│       └── cart.html
├── wsgi.py
├── requirements.txt
├── nginx.conf
├── start.sh
├── Dockerfile
└── docker-compose.yml
```

## Requisitos
- Python 3.12+
- Docker e Docker Compose

---

## Execução no Codespaces
Execute o script de inicialização:
```bash
./start.sh
```

## Execução local (Docker)
1. Build e subida dos serviços:
   ```bash
   docker compose up -d --build
   ```
2. Acesse:
   - Aplicação via Nginx: http://localhost
   - Gunicorn direto (exposto): http://localhost:8000

## Execução local (Python)
1. Crie ambiente virtual e instale dependências:
   - macOS/Linux:
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     pip install -r requirements.txt
     ```

2. Rodar com Gunicorn (recomendado):
   ```bash
   gunicorn --bind 0.0.0.0:8000 wsgi:app
   ```


---

## Deploy na AWS EC2

1. Instalar Docker e Docker Compose plugin:
   ```bash
   sudo apt update && sudo apt install -y ca-certificates curl gnupg
   sudo install -m 0755 -d /etc/apt/keyrings
   curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
   echo \
     "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
     $(. /etc/os-release && echo $VERSION_CODENAME) stable" | \
     sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
   sudo apt update && sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
   ```
2. Copie o projeto e suba os serviços:
   ```bash
   cd /var/www/basica
   sudo docker compose up -d --build
   ```
3. Acesse o IP público (porta 80). Logs:
   ```bash
   sudo docker compose logs -f
   ```