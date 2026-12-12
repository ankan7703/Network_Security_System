from pymongo import MongoClient
uri = "mongodb+srv://paulankan1001_db_user:<db_password>@cluster0.9of5ta9.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)