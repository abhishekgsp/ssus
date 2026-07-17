from pymongo import MongoClient
import streamlit as st

# MongoDB connection string
MONGO_URI = "mongodb+srv://abhishekgsp09_db_user:5ZnG52dclYzLi9Cq@cluster0.mmvqp9f.mongodb.net/?appName=Cluster0"

# Connect to MongoDB
client = MongoClient(MONGO_URI)

# Select database
db = client["my_database"]

# Select collection
collection = db["users"]

st.success("Connected to MongoDB successfully!")