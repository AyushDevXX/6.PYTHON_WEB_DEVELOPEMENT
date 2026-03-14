from flask import Blueprint, request, jsonify, make_response, render_template
from flask_bcrypt import Bcrypt
from flask_jwt_extended import (
    create_access_token,
    create_refresh_token,
    jwt_required,
    get_jwt_identity,
    set_access_cookies,
    set_refresh_cookies,
    unset_jwt_cookies
)
from db import mysql

user = Blueprint("user", __name__)
bcrypt = Bcrypt()


@user.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        data = request.get_json()
        name = data.get("name")
        email = data.get("email")
        password = data.get("password")

        if not name or not email or not password:
            return jsonify({"message": "all fields are required"}), 400

        try:
            cursor = mysql.connection.cursor()
            cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
            existing_user = cursor.fetchone()

            if existing_user:
                return jsonify({"message": "user already exists"}), 400
            
            hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")

            print("registering the user")
            print(hashed_password)

            cursor.execute(
                "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
                (name, email, hashed_password),
            )
            mysql.connection.commit()
            cursor.close()

            return jsonify({"message": "user registered successfully"}), 201
        except Exception as e:
            print(e)
            return jsonify({"message": "there is an error in registerinng the user"})

    return render_template("register.html")


@user.route("/login", methods=["GET", "POST"])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")


    if not email or not password:
        return jsonify({"message": "all fields are required"})
    
    try:
        cursor = mysql.connection.cursor()
        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()
        cursor.close()

        print(user)
        if not user or not bcrypt.check_password_hash(user[3], password):
            return jsonify({"message": "Invalid email or password"}), 400
        
        access_token = create_access_token(identity= str(user[0]))
        refresh_token = create_refresh_token(identity= str(user[0]))

        response = make_response(jsonify({"message": "login successful!!"}))
        set_access_cookies(response, access_token)
        set_refresh_cookies(response, refresh_token)

        return response
    
    except Exception as e: 
        # print(e)
        return jsonify({"message": "there is a problem in registering the user"}), 500


@user.route("/logout")
def logout():
    response = make_response(jsonify({"message": "logged out Successfully"}))
    unset_jwt_cookies(response)
    return response



# creating a protected route
@user.route("/protected")
@jwt_required()
def protected():
    print("accessing protected")
    try:
        current_user = get_jwt_identity()
        cursor = mysql.connection.cursor()
        cursor.execute("SELECT * FROM users WHERE id = %s", (current_user,))
        user = cursor.fetchone()
        cursor.close()
        return jsonify({"message": f"welocme {user[1]}"}), 200
    except Exception as e:
        print(e)
        return jsonify({"message": "can't access the procetecd route"})
    

# token ko refresh karne ke liye route
@user.route("/refresh", methods=["POST"])
@jwt_required(refresh=True)   #refresh token dena hoga
def refresh():
    try:
        current_user = get_jwt_identity()
        new_access_token = create_access_token(identity=current_user)
        response = make_response(jsonify({"message": "refreshed token successfully"}))
        set_access_cookies(response, new_access_token)
        return response
    except Exception as e:
        print(e)
        return jsonify({"message": "can't refresh the token"}), 500
    
    

