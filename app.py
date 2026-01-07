from flask import Flask

def create_app(config_name = None):
    """ Factory to create Flask application"""
    app = Flask(__name__)
    from routes.main import main_bp

    app.register_blueprint(main_bp)

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)