# CRUD_Python_Module.py
from pymongo import MongoClient
from pymongo.errors import PyMongoError

class AnimalShelterCRUD:
    def __init__(self, username, password, host='localhost', port=27017,
                 db='aac', col='animals', auth_source='aac', timeout_ms=8000):
        """
        Connect to MongoDB and authenticate.
        """
        try:
            uri = f"mongodb://{username}:{password}@{host}:{port}/?authSource={auth_source}"
            self.client = MongoClient(uri, serverSelectionTimeoutMS=timeout_ms)
            
            # fail fast: check connection
            self.client[auth_source].command("ping")
            
            self.database = self.client[db]
            self.collection = self.database[col]
        except PyMongoError as e:
            print(f"Error connecting to MongoDB: {e}")
            raise

    def create(self, document_or_list):
        try:
            if isinstance(document_or_list, dict):
                document_or_list.pop('_id', None)
                result = self.collection.insert_one(document_or_list)
                return result.acknowledged
            elif isinstance(document_or_list, list):
                for doc in document_or_list:
                    doc.pop('_id', None)
                result = self.collection.insert_many(document_or_list)
                return result.acknowledged
            return False
        except PyMongoError as e:
            print(f"Create operation failed: {e}")
            return False

    def read(self, query_dict=None):
        try:
            query = query_dict if query_dict else {}
            cursor = self.collection.find(query)
            return [doc for doc in cursor]
        except PyMongoError as e:
            print(f"Read operation failed: {e}")
            return []

    def update(self, query_dict, update_dict, multi=False):
        try:
            if multi:
                result = self.collection.update_many(query_dict, {'$set': update_dict})
            else:
                result = self.collection.update_one(query_dict, {'$set': update_dict})
            return result.modified_count
        except PyMongoError as e:
            print(f"Update operation failed: {e}")
            return 0

    def delete(self, query_dict, multi=False):
        try:
            if multi:
                result = self.collection.delete_many(query_dict)
            else:
                result = self.collection.delete_one(query_dict)
            return result.deleted_count
        except PyMongoError as e:
            print(f"Delete operation failed: {e}")
            return 0
