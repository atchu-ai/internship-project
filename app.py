from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)

# Products List
products = [
    {"id": 1, "name": "Laptop", "price": 50000},
    {"id": 2, "name": "Mobile", "price": 20000},
    {"id": 3, "name": "Headphones", "price": 2000}
]

# Cart List
cart = []

# Home Page
@app.route("/")
def home():
    return render_template("index.html", products=products)

# Add to Cart
@app.route("/add/<int:id>")
def add_to_cart(id):
    for p in products:
        if p["id"] == id:
            cart.append(p)
    return redirect(url_for("cart_page"))

# Cart Page
@app.route("/cart")
def cart_page():
    return render_template("cart.html", cart=cart)

if __name__ == "__main__":
    app.run(debug=True)