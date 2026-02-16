# FastAPI Starter

A simple FastAPI project for learning and building REST APIs.

## 🚀 Features

* FastAPI framework
* Automatic Swagger documentation
* Modular project structure
* Ready for extension


## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/fastapi-starter.git
cd fastapi-starter
```

Create virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### Mac / Linux

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```


## ▶️ Run the Application

```bash
uvicorn main:app --reload
```

App will run at:

```
http://127.0.0.1:8000
```


## 📘 API Documentation

Swagger UI:

```
http://127.0.0.1:8000/docs
```

ReDoc:

```
http://127.0.0.1:8000/redoc
```


## 📁 Project Structure (Example)

```
fastapi-starter/
│── main.py
│── requirements.txt
│── README.md
```


## 📌 Requirements

* Python 3.9+
* FastAPI
* Uvicorn


## 🛠 Future Improvements

* Add authentication (JWT)
* Connect database
* Add Docker support
* Add testing