"""
Módulo de rotas da aplicação Flask.

Este módulo define todas as rotas da aplicação, incluindo endpoints para páginas HTML e API endpoints para dados em formato JSON.

Attributes:
    bp: Blueprint principal da aplicação contendo todas as rotas.
    mock_cart: Lista global simulando carrinho de compras em memória.

Routes:
    GET /: Página inicial (redireciona para eventos)
    GET /events: Página de listagem de eventos
    GET /cart: Página do carrinho de compras
    GET /api/events/: API endpoint para listar eventos
    GET /api/cart/: API endpoint para listar itens do carrinho
    POST /api/cart/add: API endpoint para adicionar item ao carrinho
"""

from flask import Blueprint, jsonify, render_template
from .data import get_events, get_cart

bp = Blueprint('main', __name__)

mock_cart = get_cart()

@bp.route('/', methods=['GET'])
def events_page_index():
    return render_template('events.html')

@bp.route('/events', methods=['GET'])
def events_page():
    return render_template('events.html')

@bp.route('/cart', methods=['GET'])
def cart_page():
    return render_template('cart.html')

@bp.route('/api/events/', methods=['GET'])
def api_events():
    return jsonify(get_events())

@bp.route('/api/cart/', methods=['GET'])
def api_cart():
    return jsonify(mock_cart)

@bp.route('/api/cart/add', methods=['POST'])
def api_cart_add():
    item = {
        "event_name": "Midnight Rock Concert",
        "date": "12/08/2025",
        "localization": "Allianz Parque",
        "local": "Cadeira Superior",
        "lote": "1",
        "meia": False,
        "value": 500.00,
        "qtd": 1,
        "image": "https://c.pxhere.com/photos/b5/4c/photo-1621938.jpg!d",
    }
    mock_cart.append(item)
    return jsonify({"message": "Item adicionado ao carrinho", "status": "success"}), 201