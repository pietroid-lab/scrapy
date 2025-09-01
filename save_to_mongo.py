import json
from pymongo import MongoClient
from pymongo.server_api import ServerApi

def save_to_mongo(json_file="pokemons.json", db_name="pokemon-data", collection_name="pokedex", mongo_uri="mongodb+srv://pietro-lab:batata@pokemon-cluster.9gbfjl7.mongodb.net/?retryWrites=true&w=majority&appName=pokemon-cluster"):
    """
    Carrega os dados de um JSON e salva no MongoDB
    """

    client = MongoClient(mongo_uri, server_api=ServerApi('1'))
    db = client[db_name]
    collection = db[collection_name]

    with open(json_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    if isinstance(data, list):
        result = collection.insert_many(data)
        print(f"{len(result.inserted_ids)} documentos inseridos em '{db_name}.{collection_name}'")
    else:
        result = collection.insert_one(data)
        print(f"1 documento inserido em '{db_name}.{collection_name}'")

    client.close()

if __name__ == "__main__":
    save_to_mongo()
