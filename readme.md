# User Registration System

A simple **Flask + MySQL** web application for registering users and viewing stored data.

## Features
- Register users with username, password, and phone  
- Store user details in MySQL  
- Display all registered users in a web page  
- API endpoint support with JSON responses  

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/abh616/User_Registration_System.git
cd User_Registration_System
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```
*(If missing, install manually: `pip install flask mysql-connector-python`)*

### 3. Configure Database
Create a MySQL database:
```sql
CREATE DATABASE my_api_project;
USE my_api_project;

CREATE TABLE users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(100),
  password VARCHAR(100),
  phone VARCHAR(15)
);
```

Update your MySQL credentials in `config.py`.

### 4. Run the app
```bash
python app.py
```
Visit: `http://127.0.0.1:5000/`

## Routes
| Route | Method | Description |
|-------|---------|-------------|
| `/` | GET | Registration form |
| `/register` | POST | Register via API |
| `/submit` | POST | Register via form |
| `/users` | GET | View all users |

## Tech Stack
Flask, MySQL, HTML (Jinja2 Templates)
