from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_admin import Admin
from flask_admin.contrib.sqla import ModelView

app = Flask(__name__)

# -------------------
# Database config
# -------------------
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///library.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "secret"

db = SQLAlchemy(app)

# -------------------
# Model
# -------------------
class Request(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    request_type = db.Column(db.String(50))
    book_title = db.Column(db.String(100))
    author = db.Column(db.String(100))
    details = db.Column(db.Text)

    def __repr__(self):
        return self.full_name


# -------------------
# Admin
# -------------------
admin = Admin(app, name="Library Admin")
admin.add_view(ModelView(Request, db.session))


# -------------------
# Pages
# -------------------
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/services")
def services():
    return render_template("services.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/form")
def form_page():
    return render_template("form.html")


# -------------------
# API
# -------------------
@app.route("/api/submit", methods=["POST"])
def submit_form():
    data = request.get_json()

    new_request = Request(
        full_name=data.get("fullName"),
        email=data.get("email"),
        phone=data.get("phone"),
        request_type=data.get("requestType"),
        book_title=data.get("bookTitle"),
        author=data.get("author"),
        details=data.get("details")
    )

    db.session.add(new_request)
    db.session.commit()

    return jsonify({"message": "تم حفظ الطلب بنجاح ✅"}), 200


# -------------------
# Run
# -------------------
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
