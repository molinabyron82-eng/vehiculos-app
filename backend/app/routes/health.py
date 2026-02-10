from flask import Blueprint, jsonify
from app import db
from sqlalchemy import text

health_bp = Blueprint('health', __name__)

@health_bp.route('/health')
def health_check():
    """
    Endpoint de Health Check.
    Verifica el estado del servicio y la conexión a la BD.
    """
    try:
        # Intenta una consulta simple para verificar la conexión a la BD
        db.session.execute(text('SELECT 1'))
        return jsonify({"status": "ok", "database": "ok"}), 200
    except Exception as e:
        return jsonify({"status": "error", "database": "error", "details": str(e)}), 503