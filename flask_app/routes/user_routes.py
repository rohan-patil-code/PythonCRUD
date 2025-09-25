from flask import Blueprint,request,jsonify
from flask_app.extensions import db
from flask_app.models.user import User

controller = Blueprint("user",__name__)

#Create User

@controller.route("/",methods=["POST"])
def create_user():
    data = request.get_json()
    user=User(name=data["name"],email=data["email"])
    db.session.add(user)
    db.session.commit()
    return jsonify(user.to_dict()),201

#Read All Users
@controller.route("/",methods=["GET"])
def get_users():
    # users=db.session.query(User).all()
    users = User.query.all()
    return jsonify([u.to_dict() for u in users])

#find user by id
@controller.route("/<int:user_id>",methods=["GET"])
def finby_id(user_id):
    user=User.query.get(user_id)
    if not user:
        return jsonify({"error":"user not found !"}), 404
    return jsonify(user.to_dict())

# find by name
@controller.route("/name/<string:name>",methods=["GET"])
def findby_name(name):
    user=User.query.filter_by(name=name).all()
    print(name)
    print(user)
    if not user:
        return jsonify({"error":"user not found by name !"})
    return jsonify([u.to_dict() for u in user])

# delete by id
@controller.route("/delete/<int:user_id>",methods=["DELETE"])
def delby_id(user_id):
    user=User.query.get(user_id)
    if not user:
        return jsonify({"error":"user not found"}),404
    
    db.session.delete(user)
    db.session.commit()

    return jsonify("user deleted success")

#update by id

@controller.route("/update/<int:user_id>",methods=["PUT"])
def updateby_id(user_id):
    user=User.query.get(user_id)
    print(user)
    print(user_id)
    if not user:
        return jsonify({"error":"user not found"})
    data=request.get_json()
    print(data)
    user.name=data["name"]
    user.email=data["email"]
    print(user)
    db.session.commit()
    return jsonify("user updates success")