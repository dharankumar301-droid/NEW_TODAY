# 🏨 Hotel Management System (Flask + MongoDB)

## 👨‍💻 Developed By

**Name:** Dharan Kumar Poojari
**Email:** [dharankumarpoojari@gmail.com](mailto:dharankumarpoojari@gmail.com)

---

## 📌 Project Overview

This project is a **Hotel Management System** built using **Flask (Python)** and **MongoDB**. It allows users to register, log in, view rooms, and book rooms, while the admin can manage rooms and bookings.

The system supports **image uploads, session management, and real-time booking handling**.

---

## 🚀 Features

### 👤 User Features

* User Registration & Login
* View available rooms
* Book rooms with date selection
* View booking history (Dashboard)

### 🔐 Admin Features

* Admin login
* Add new rooms (with image upload)
* Update room details
* Delete rooms
* View all bookings
* Accept / Reject bookings

### 📊 System Features

* MongoDB database integration
* Session-based authentication
* File upload handling (room images)
* Booking price calculation
* Real-time data rendering

---

## 🧠 Technologies Used

* **Python**
* **Flask**
* **MongoDB** (via PyMongo)
* **HTML / CSS (Templates)**
* **Jinja2**
* **Werkzeug (File Handling)**
* **Datetime Module**

---

## 📂 Project Structure

```id="h8g3q1"
project/
│
├── app.py                 # Main Flask application
├── templates/             # HTML templates
├── static/
│   └── uploads/           # Uploaded room images
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Step 1: Clone the Repository

```bash id="8m2n7r"
git clone <your-repo-link>
cd project
```

---

### Step 2: Install Dependencies

```bash id="u6y9o1"
pip install -r requirements.txt
```

---

### Step 3: Setup MongoDB

Go to MongoDB Atlas and:

* Create a cluster
* Add a database user
* Allow IP access (`0.0.0.0/0`)
* Copy your connection string

Update in `app.py`:

```python id="s9w2kq"
MongoClient("your_connection_string")
```

---

## ▶️ Run the Project

```bash id="d3p8vx"
python app.py
```

Then open:

```id="2o7lqp"
http://127.0.0.1:5500/
```

---

## 🎯 Usage

### 👤 User Flow

* Register → Login → View Rooms → Book Room

### 🔐 Admin Flow

* Login → Add Rooms → Manage Bookings

---

## ⚠️ Important Notes

* Ensure MongoDB connection is working
* Use proper image formats (jpg, png)
* Change default admin credentials before deployment
* Do NOT expose database password publicly

---

## 🔥 Future Enhancements

* Online payment integration
* Email/SMS booking confirmation
* Room availability calendar
* Role-based authentication
* Dashboard analytics
* Deployment on cloud (AWS / Render)

---

## 📬 Contact

For queries or collaboration:

📧 [dharankumarpoojari@gmail.com](mailto:dharankumarpoojari@gmail.com)


