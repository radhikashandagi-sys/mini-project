## Users REST API
A simple REST API built using FastAPI and SQLite to store and manage user information in an address_book.db database.

## Project Files
one.py – Main API application code.
requirements.txt – Required Python packages.
#Technologies Used
Python
FastAPI
SQLite
REST API
Uvicorn
## How to Run the Project
### 1. Clone the Repository
bash
git clone <your-repository-url>
cd <repository-folder>

### 2. Install Dependencies
bash
pip install -r requirements.txt

### 3. Start the Server
bash
python one.py


The server will run at:

text
http://127.0.0.1:8000

## API Documentation

FastAPI provides interactive API documentation at:

text
http://127.0.0.1:8000/docs


You can also test the API using Postman.

## API Endpoints
Method	Endpoint	Description
GET	/users/	Retrieve all users
POST	/users/	Add a new user
GET	/users/{user_id}	Retrieve a user by ID
PUT	/users/{user_id}	Update user information
DELETE	/users/{user_id}	Delete a user
### Example Request
POST / PUT – JSON Body
json
{
  "first_name": " RADHIKA",
  "last_name": "S"
}

## Features
Create new users.
Retrieve all users.
Retrieve individual users by ID.
Update existing user information.
Delete users.
Store user data using SQLite.
Interactive API documentation using FastAPI Swagger UI.
Project Objective

The main objective of this project is to understand and implement CRUD (Create, Read, Update, Delete) operations using Python, FastAPI, and SQLite.

## Author

Developed as a Python REST API project.
