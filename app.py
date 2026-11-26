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



# Todo 3: Change images for the categories section and change wording as well as aesthetic
# Todo 4: Celestia Botanica difference section needs to change: pic, frame, words,everything
# Todo 5: Customize footer so it stays on the very bottom and aesthetically looks better (font & color) make sure that it has cta and remove fluff

# Todo: Completed:
# Todo 1: Find another video appropriate for the homepage, keeping this one for events page
# Todo 2: Change h1 for main page