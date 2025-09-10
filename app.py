from flask import Flask, jsonify
from db import db, ma
from config import Config
from controllers.student_controller import StudentController
from controllers.application_controller import ApplicationController
from flask_migrate import Migrate

migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    ma.init_app(app)
    migrate.init_app(app,db)
    # Register controllers
    StudentController(app)
    ApplicationController(app)

    # Global error handler
    @app.errorhandler(Exception)
    def handle_error(e):
        code = getattr(e, "code", 500)
        msg = str(e)
        return jsonify({"error": msg}), code

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host="0.0.0.0", port=8080)
