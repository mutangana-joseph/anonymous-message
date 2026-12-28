from app.routes.home_routes import home_bp
from app.routes.message_routes import message_bp

def register_blueprints(app):
    app.register_blueprint(home_bp)
    app.register_blueprint(message_bp)