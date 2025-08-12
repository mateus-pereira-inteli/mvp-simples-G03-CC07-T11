"""
WSGI entry point para a aplicação Flask.

Este módulo inicializa e configura a aplicação Flask para produção
usando um servidor WSGI compatível como Gunicorn.
"""

from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)