from flask import Flask
from app.routes.public_routes import public_routes
from app.routes.auth_routes import auth_routes

app = Flask(__name__)
app.secret_key = "your_secret_key_here"

# Register Blueprints
app.register_blueprint(public_routes)
app.register_blueprint(auth_routes)

if __name__ == '__main__':
    app.run(debug=True)