from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", homepage=True)

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    #if request.form.get("website"):
     #   return redirect(url_for("contact"))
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
