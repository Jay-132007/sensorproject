from pymongo.mongo_client import MongoClient
import json
import pandas as pd
import numpy as np

# url 
uri="mongodb+srv://nadkarnijay14_db_user:1IplOf6rNucJfeA6@clustersensor.bqr8l1s.mongodb.net/"

# create new client 
client=MongoClient(uri)

# database name and collection name 
DATABASE_NAME="sensorDB"
COLLECTION_NAME="waferfault"

df=pd.read_csv(r"C:\Users\Nadkarni Omkar\OneDrive\Desktop\PW COURSE\sensor_project\notebooks\wafer_23012020_041211.csv")
print(df.head())

df=df.drop("Unnamed: 0",axis=1)

json_record=list(json.loads(df.T.to_json()).values())
print(json_record)

client[DATABASE_NAME][COLLECTION_NAME].insert_many(json_record)
