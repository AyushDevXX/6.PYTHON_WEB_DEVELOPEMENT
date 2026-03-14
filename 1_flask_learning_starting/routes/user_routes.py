from flask import Blueprint
from flask import request
from controllers.user_controller import signup_user, login_user

# Create a Blueprint for user-related routes
userroute = Blueprint('usercontroller', __name__)

@userroute.route("/signup", methods=["POST"])
def handle_signup():
    data = request.get_json()  # Get the data from the POST request
    return signup_user(data)

  
@userroute.route("/login", methods=["POST"])
def handle_login():
    data = request.get_json()  # Get the data from the POST request
    return login_user(data)
