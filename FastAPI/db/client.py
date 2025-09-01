from pymongo import MongoClient

# Base de Datos Local
# db_client = MongoClient().local

# Base de Datos Remoto
db_client = MongoClient("mongodb+srv://marellano:Bear2025.@cluster0.3841tyl.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0").test