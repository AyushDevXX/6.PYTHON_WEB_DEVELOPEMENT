from flask import request,jsonify
from flask import make_response
from werkzeug.security import generate_password_hash
from models.user import User
from models.conn import db

# def signup_user(data):
#     try:
#         # Get data from request
#         name = data.get("name")
#         email = data.get("email")
#         password = data.get("password")

#         # Create a new user instance
#         new_user = User(name=name, email=email, password=password)

#         # Add user to the session and commit to the database
#         db.session.add(new_user)
#         db.session.commit()

#         return jsonify({"success": True, "message": "User created successfully!"})

#     except Exception as e:
#         return jsonify({"success": False, "message": str(e)})



def signup_user(data):
    try:
        # Get data from request
        data = request.get_json()
        name = data.get("name")
        email = data.get("email")
        password = data.get("password")

        # Sync DB query to check if user already exists
        user = User.query.filter_by(email=email).first()

        if user:
            return make_response(jsonify({"success": False, "message": "User already exists with this email."}), 409)

        # Hash password and create new user
        hashed_password = generate_password_hash(password)
        new_user = User(name=name, email=email, password=hashed_password)

        db.session.add(new_user)
        db.session.commit()

        return make_response(jsonify({"success": True, "message": "User created successfully!"}), 201)

    except Exception as e:
        return make_response(jsonify({"success": False, "message": str(e)}), 500)


def login_user():
    pass
    # try:
    #     data = request.get_json()
    #     email = data.get("email")
    #     password = data.get("password")

    #     user = User.query.filter_by(email=email).first()  # Synchronous query

    #     if user and check_password_hash(user.password, password):
    #         return jsonify({"success": True, "message": "Login successful!"})
    #     else:
    #         return jsonify({"success": False, "message": "Invalid credentials!"})

    # except Exception as e:
    #     return jsonify({"success": False, "message": str(e)})



# def signup_user(data):
#     try:
#         # Get data from request
#         name = data.get("name")
#         email = data.get("email")
#         password = data.get("password")

#         # Create a new user instance
#         new_user = User(name=name, email=email, password=password)

#         # Add user to the session and commit to the database
#         db.session.add(new_user)
#         db.session.commit()

#         return jsonify({"success": True, "message": "User created successfully!"})

#     except Exception as e:
#         return jsonify({"success": False, "message": str(e)})