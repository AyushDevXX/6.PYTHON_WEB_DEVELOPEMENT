from flask import Flask, render_template, jsonify
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from routes.user_route import user
from config import config
from db import init_db, mysql
from datetime import timedelta


app = Flask(__name__)
app.config.from_object(config)
# Access token aur Refresh token ki expiry time set karna
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(minutes=30)  # 30 minutes ka expiry time

init_db(app)
CORS(app, supports_credentials=True)
jwt = JWTManager(app)

# registering the routes blueprints
app.register_blueprint(user, url_prefix="/user")


# example route
@app.route("/", methods=["GET"])
def index():
    return "hello world"

if __name__ == "__main__":
    app.run(debug=True)