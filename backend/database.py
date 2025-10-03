from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client.todo_db
collection = db.todos

def get_all_todos():
    return list(collection.find({}, {"_id": 1, "title": 1, "done": 1}))

def add_todo(todo):
    return collection.insert_one(todo).inserted_id

def update_todo(todo_id, new_data):
    from bson.objectid import ObjectId
    return collection.update_one({"_id": ObjectId(todo_id)}, {"$set": new_data})

def delete_todo(todo_id):
    from bson.objectid import ObjectId
    return collection.delete_one({"_id": ObjectId(todo_id)})
