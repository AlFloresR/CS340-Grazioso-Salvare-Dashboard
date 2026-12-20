"""
CRUD_Python_Module.py

A reusable Python module that provides CRUD (Create, Read, Update, Delete)
access to the Austin Animal Center (AAC) "animals" collection in MongoDB.

Supports all four operations: create, read, update, and delete.

Author: Alvaro Flores
Course: CS-340 Client/Server Development, SNHU
"""

from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter(object):
    """CRUD operations for the animals collection in the AAC database."""

    def __init__(self, username, password,
                 host="localhost", port=27017,
                 database="aac", collection="animals"):
        """
        Connect and authenticate to MongoDB when the class is instantiated.

        :param username: MongoDB account name (for example, "aacuser")
        :param password: password for that account
        :param host: MongoDB server host name (default: localhost in Codio)
        :param port: MongoDB server port (default: 27017)
        :param database: database to use (default: "aac")
        :param collection: collection to use (default: "animals")
        :raises ConnectionError: if the connection or authentication fails
        """
        try:
            # authSource="admin" because aacuser was created in the admin
            # database, even though its role is on the aac database.
            self.client = MongoClient(
                host=host,
                port=port,
                username=username,
                password=password,
                authSource="admin",
                serverSelectionTimeoutMS=5000,
            )
            # MongoClient connects lazily, so run a quick command to confirm
            # the server is reachable and the credentials are valid.
            self.client.admin.command("ping")
            self.database = self.client[database]
            self.collection = self.database[collection]
        except PyMongoError as error:
            raise ConnectionError(
                "Could not connect to MongoDB as '{}': {}".format(
                    username, error)
            )

    def create(self, data):
        """
        Insert a single document into the collection (the C in CRUD).

        :param data: a dictionary of key/value pairs to insert
        :return: True if the insert succeeded, otherwise False
        """
        # Validate the input before calling the database.
        if not isinstance(data, dict) or not data:
            print("Create failed: data must be a non-empty dictionary.")
            return False

        try:
            result = self.collection.insert_one(data)
            return result.acknowledged
        except PyMongoError as error:
            print("Create failed: {}".format(error))
            return False

    def read(self, query):
        """
        Query for documents in the collection (the R in CRUD).

        Uses find() rather than find_one(), so every matching document is
        returned. find() gives back a cursor, which is converted to a list.

        :param query: a dictionary of key/value pairs to match
        :return: a list of matching documents, or an empty list if the
                 query is invalid, nothing matches, or an error occurs
        """
        if not isinstance(query, dict):
            print("Read failed: query must be a dictionary.")
            return []

        try:
            cursor = self.collection.find(query)
            return list(cursor)
        except PyMongoError as error:
            print("Read failed: {}".format(error))
            return []

    def update(self, query, new_values):
        """
        Update every document that matches the query (the U in CRUD).

        :param query: a dictionary of key/value pairs that selects documents
        :param new_values: a dictionary of fields to change, for example
                           {"name": "Max"}. Plain fields are wrapped in $set.
                           An update operator such as {"$inc": {...}} may
                           also be passed directly.
        :return: the number of documents modified (0 on failure)
        """
        if not isinstance(query, dict) or not query:
            print("Update failed: query must be a non-empty dictionary.")
            return 0
        if not isinstance(new_values, dict) or not new_values:
            print("Update failed: new_values must be a non-empty dictionary.")
            return 0

        # Wrap plain field/value pairs in $set so only those fields change.
        if not all(key.startswith("$") for key in new_values):
            new_values = {"$set": new_values}

        try:
            result = self.collection.update_many(query, new_values)
            return result.modified_count
        except PyMongoError as error:
            print("Update failed: {}".format(error))
            return 0

    def delete(self, query):
        """
        Remove every document that matches the query (the D in CRUD).

        An empty query is refused so the whole collection cannot be
        deleted by accident.

        :param query: a non-empty dictionary of key/value pairs to match
        :return: the number of documents removed (0 on failure)
        """
        if not isinstance(query, dict) or not query:
            print("Delete failed: query must be a non-empty dictionary.")
            return 0

        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except PyMongoError as error:
            print("Delete failed: {}".format(error))
            return 0
