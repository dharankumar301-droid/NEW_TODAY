from flask import Flask, render_template, request, session, redirect, url_for, flash
import os
from pymongo import MongoClient
from datetime import datetime
from bson import ObjectId
from werkzeug.utils import secure_filename

api = Flask(__name__)

# Secret key from environment / Streamlit Secrets
api.secret_key = os.getenv("SECRET_KEY", "default_secret_key")

# MongoDB URL from environment / Streamlit Secrets
MONGO_URL = os.getenv("MONGO_URL")

if not MONGO_URL:
    raise ValueError("MONGO_URL is missing. Add it in Secrets.")

cluster = MongoClient(MONGO_URL)

db = cluster["hotelmanagement"]
uregister = db["uregister"]
rooms = db["rooms"]
bookings = db["bookings"]

UPLOAD_FOLDER = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "static",
    "uploads"
)

api.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@api.route("/")
def index():
    return render_template("home.html")


@api.route("/about")
def about():
    return render_template("about.html")


@api.route("/admin")
def admin():
    return render_template("admin.html")


@api.route("/book")
def book():
    return render_template("book.html")


@api.route("/register")
def register():
    return render_template("signup.html")


@api.route("/loginpage")
def loginpage():
    return render_template("login.html")


@api.route("/contact")
def contact():
    return render_template("contact.html")


@api.route("/signupaction", methods=["POST"])
def signupact():
    username = request.form.get("name")
    useremail = request.form.get("email")
    password = request.form.get("password")
    confirmpass = request.form.get("confirm-password")

    user = uregister.find_one({"name": username})

    if user:
        return render_template("signup.html", status="Username already exists")

    if password != confirmpass:
        return render_template("signup.html", status="Passwords do not match")

    uregister.insert_one({
        "name": username,
        "email": useremail,
        "password": password
    })

    return render_template(
        "signup.html",
        status="User registered successfully. Please login."
    )


@api.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user = uregister.find_one({"name": username})

        if user and user["password"] == password:
            session["user"] = username
            return redirect(url_for("user_dashboard"))

        return render_template("login.html", status="Invalid credentials")

    return render_template("login.html")


@api.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("index"))


@api.route("/view_rooms")
def view_rooms():
    if "user" not in session:
        return redirect(url_for("login"))

    rooms_data = rooms.find()
    return render_template("view_rooms.html", rooms=rooms_data)


@api.route("/addroom", methods=["POST"])
def add_room():
    room_number = request.form.get("room_number")
    room_type = request.form.get("room_type")
    capacity = request.form.get("capacity")
    price = request.form.get("price")

    image_file = request.files.get("room_image")

    if not image_file or image_file.filename == "":
        return "No image uploaded"

    if allowed_file(image_file.filename):
        filename = secure_filename(image_file.filename)
        filename = datetime.now().strftime("%Y%m%d_%H%M%S_") + filename

        image_path = os.path.join(api.config["UPLOAD_FOLDER"], filename)
        image_file.save(image_path)

        room = {
            "room_number": room_number,
            "room_type": room_type,
            "capacity": int(capacity),
            "price": float(price),
            "room_image": filename
        }

        rooms.insert_one(room)
        flash("Room added successfully")
        return redirect(url_for("admin_view_rooms"))

    return "Invalid file type"


@api.route("/adminviewrooms")
def admin_view_rooms():
    rooms_data = list(rooms.find())

    for room in rooms_data:
        room["_id"] = str(room["_id"])

    return render_template("admin_view_rooms.html", rooms=rooms_data)


@api.route("/delete_room/<room_id>")
def admin_delete_room(room_id):
    rooms.delete_one({"_id": ObjectId(room_id)})
    return redirect(url_for("admin_view_rooms"))


@api.route("/book_room", methods=["POST"])
def book_room():
    if "user" not in session:
        return render_template("error.html", message="Please login first")

    room_id = request.form.get("room_id")
    check_in = datetime.strptime(request.form.get("check_in"), "%Y-%m-%d")
    check_out = datetime.strptime(request.form.get("check_out"), "%Y-%m-%d")

    room = rooms.find_one({"_id": ObjectId(room_id)})

    if not room:
        return render_template("error.html", message="Room not found")

    days = (check_out - check_in).days
    total_price = days * room["price"]

    booking = {
        "room_id": room_id,
        "room_number": room["room_number"],
        "username": session["user"],
        "days": days,
        "total_price": total_price,
        "start_date": check_in,
        "end_date": check_out,
        "status": "pending",
        "booked_at": datetime.utcnow()
    }

    bookings.insert_one(booking)

    return render_template(
        "success.html",
        room=room,
        days=days,
        total_price=total_price,
        start_date=check_in,
        end_date=check_out
    )


@api.route("/user_dashboard")
def user_dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    username = session["user"]
    user_bookings = bookings.find({"username": username})

    return render_template("user_dashboard.html", bookings=user_bookings)


@api.route("/admin_bookings")
def admin_bookings():
    all_bookings = list(bookings.find())

    for booking in all_bookings:
        booking["_id"] = str(booking["_id"])

    return render_template("admin_bookings.html", bookings=all_bookings)


@api.route("/update_booking_status/<booking_id>/<status>")
def update_booking_status(booking_id, status):
    if status not in ["accepted", "rejected"]:
        flash("Invalid status")
        return redirect(url_for("admin_bookings"))

    bookings.update_one(
        {"_id": ObjectId(booking_id)},
        {"$set": {"status": status}}
    )

    flash(f"Booking {status}")
    return redirect(url_for("admin_bookings"))


if __name__ == "__main__":
    api.run(port=5500, debug=True)