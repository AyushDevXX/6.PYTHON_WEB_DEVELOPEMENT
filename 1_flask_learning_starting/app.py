from flask import Flask, request
from models.conn import create_app, db
from routes.user_routes import userroute
from routes.task_routes import taskroute

# Initialize the Flask app and SQLAlchemy
app, db = create_app()

# Ensure database tables are created
with app.app_context():
    db.create_all()  # Create tables defined in models like 'User'

# Register blueprints (routes)
app.register_blueprint(userroute, url_prefix="/user")
app.register_blueprint(taskroute, url_prefix="/task")

@app.route("/", methods=["GET"])
def hello():
    return "Hello, World!"


# handling path parameters
@app.route("/checkone/<param1>/two/<param2>/three/<param3>", methods=["GET"])
def checkone(param1, param2, param3):   # path parameters passed in function
    print(param1, param2, param3)
    return f"param1: {param1}, param2: {param2}, param3: {param3}"

# handling query parameters
@app.route("/checktwo", methods=["GET"])
def checkquery():
    name = request.args.get("name")   #method to get query parameters
    id = request.args.get("id")
    print(f"name is {name} and id is {id}")
    return f"name is {name} id is {id}"


if __name__ == "__main__":
    app.run(debug=True, use_reloader=True)
