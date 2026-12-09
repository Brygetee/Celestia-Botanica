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



# Todo 1: CHANGE SIZE OF CONTACT FORM TO MATCH ABOUT PAGE
# Todo 2: CREATE BACKEND FOR IT.
# Todo 3: CORRECT LINKS TO GALLERY PAGE FOR SHOP PAGE
# Todo 4: FIX CONTACT PAGE HERO
# Todo 5: FIX FOOTER AND HEADER
# Todo 6: CREATE A FAQ PAGE
# Todo 7: DOUBLE CHECK ALL LINKS
# Todo 7: FIX MOBILE RESPONSIVENESS


# Todo: Completed:
# Todo 1: Find another video appropriate for the homepage, keeping this one for events page
# Todo 2: Change h1 for main page