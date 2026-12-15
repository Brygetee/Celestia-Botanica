import os
import html
from flask import Flask, render_template, request, redirect, url_for, flash
from dotenv import load_dotenv
import resend

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")
resend.api_key = os.getenv("RESEND_API_KEY")

# (form field name, label shown in the email)
FIELDS = [
    ("reason", "Reason"),
    ("selected_arrangement", "Selected Arrangement"),
    ("name", "Name"),
    ("email", "Email"),
    ("phone", "Phone"),
    ("instagram", "Instagram"),
    ("contact_method", "Best Way to Reach"),
    ("occasion", "Occasion"),
    ("needed_by", "Date Needed"),
    ("budget", "Budget"),
    ("palette", "Colors & Flowers"),
    ("arrangement_style", "Style"),
    ("inspiration", "Inspiration Link"),
    ("venue", "Venue"),
    ("guest_count", "Guest Count"),
    ("fulfillment", "Delivery / Pickup"),
    ("delivery_address", "Delivery Address"),
    ("delivery_city", "City"),
    ("delivery_zip", "Zip"),
    ("card_message", "Card Message"),
    ("message", "Message"),
    ("referral", "How They Found Us"),
]


@app.route("/")
def home():
    return render_template("index.html", homepage=True)

@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        # Honeypot: bots fill this hidden field
        if request.form.get("website"):
            return redirect(url_for("contact"))

        # Collect all submitted values
        data = {key: request.form.get(key, "").strip() for key, _ in FIELDS}

        # check of required fields
        if not data["name"] or not data["email"] or not data["message"]:
            flash("Please fill in your name, email, and message.", "error")
            return redirect(url_for("contact"))

        # Build the email
        rows = ""
        for key, label in FIELDS:
            value = data[key]
            if value:
                pretty = value.replace("_", " ").title() if key in ("reason", "occasion", "budget", "arrangement_style", "fulfillment", "contact_method", "referral") else value
                rows += f"<p><strong>{label}:</strong> {html.escape(pretty)}</p>"

        reason_label = data["reason"].replace("_", " ").title() or "General"

        try:
            resend.Emails.send({
                "from": os.getenv("CONTACT_FROM_EMAIL"),
                "to": [os.getenv("CONTACT_TO_EMAIL")],
                "reply_to": data["email"],
                "subject": f"New Inquiry: {reason_label} — {data['name']}",
                "html": rows,
            })
            flash("Thank you! Your inquiry has been sent.", "success")
        except Exception as e:
            print("Resend error:", e)
            flash("Something went wrong. Please try again or email us directly.", "error")

        return redirect(url_for("contact"))

    return render_template("contact.html")


@app.route("/shop")
def shop():
    return render_template("shop.html")

@app.route("/gallery")
def gallery():
    return render_template("gallery.html")

@app.route("/occasions")
def occasions():
    return render_template("occasions.html")

@app.route("/faq")
def faq():
    return render_template("faq.html")

@app.route("/shipping_and_delivery")
def shipping_and_delivery():
    return render_template("shipping_and_delivery.html")


if __name__ == "__main__":
    app.run(debug=True, port=4001)