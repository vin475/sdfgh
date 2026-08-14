from flask import Flask, jsonify

from database import db

from models.usuario import Usuario
from models.chamado import Chamado

from controllers.usuario_controller import usuario_controller
from controllers.chamado_controller import chamado_controller


def create_app():

    app = Flask(__name__)

    # Configuração do banco SQLite
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///helpdesk.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Inicializa o SQLAlchemy
    db.init_app(app)

    # Registra os Controllers
    app.register_blueprint(usuario_controller)
    app.register_blueprint(chamado_controller)

    # Endpoint de estatísticas
    @app.get("/estatisticas")
    def estatisticas():

        total_usuarios = Usuario.query.count()

        total_chamados = Chamado.query.count()

        chamados_abertos = Chamado.query.filter_by(
            status="Aberto"
        ).count()

        chamados_em_atendimento = Chamado.query.filter_by(
            status="Em atendimento"
        ).count()

        chamados_encerrados = Chamado.query.filter_by(
            status="Encerrado"
        ).count()

        return jsonify({
            "usuarios": total_usuarios,
            "chamados": total_chamados,
            "abertos": chamados_abertos,
            "em_atendimento": chamados_em_atendimento,
            "encerrados": chamados_encerrados
        })

    # Cria as tabelas do banco
    with app.app_context():
        db.create_all()

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)