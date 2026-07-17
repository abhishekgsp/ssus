import streamlit as st
from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017")

# Select database and collection
db = client["my_database"]
collection = db["students"]

st.title("Student Database App")

name = st.text_input("Enter student name")
age = st.number_input("Enter age", min_value=1)

if st.button("Save Student"):
    collection.insert_one({
        "name": name,
        "age": age
    })
    st.success("Student saved!")

st.subheader("Students List")

students = collection.find()

for student in students:
    st.write(student)