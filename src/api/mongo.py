from pymongo import MongoClient
import os

MONGO_URI = os.getenv("MONGO_URI", "mongodb+srv://pacmaze_db_user:99CteXHk5bcegb14@clusterter.v30pxaw.mongodb.net/?appName=ClusterTER")
client = MongoClient(MONGO_URI)
db = client["pacman"]
mazes_collection = db["mazes"]