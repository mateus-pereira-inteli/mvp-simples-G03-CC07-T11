"""
Módulo de inicialização da aplicação Flask.

Este módulo contém a factory function para criação da aplicação Flask,
configurando blueprints e extensões necessárias.

Functions:
    create_app: Factory function que cria e configura uma instância da aplicação Flask.
"""

from flask import Flask


def create_app():
    """
    Factory function para criar e configurar a aplicação Flask.
    
    Cria uma nova instância da aplicação Flask, registra blueprints
    e configura extensões necessárias para o funcionamento da aplicação.
    
    Returns:
        Flask: Instância configurada da aplicação Flask.
        
    Example:
        >>> app = create_app()
        >>> app.run()
    """
    app = Flask(__name__)

    from .routes import bp as main_bp
    app.register_blueprint(main_bp)

    return app