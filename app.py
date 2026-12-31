from flask import Flask, render_template, redirect, url_for, session, request

app = Flask(__name__)
app.secret_key = "simple-cart-secret-key"

# Sample drinks. Replace these with your assignment products later.
products = [
    {
        "id": 1,
        "name": "Citrus Spritz",
        "kind": "Bright · bubbly · 4 cans",
        "price": 12,
        "emoji": "🍊",
        "color": "orange",
    },
    {
        "id": 2,
        "name": "Berry Apéritif",
        "kind": "Juicy · floral · 1 bottle",
        "price": 18,
        "emoji": "🍇",
        "color": "berry",
    },
    {
        "id": 3,
        "name": "Ginger Fizz",
        "kind": "Spicy · crisp · 4 cans",
        "price": 14,
        "emoji": "🍋",
        "color": "yellow",
    },
    {
        "id": 4,
        "name": "Garden Tonic",
        "kind": "Herbal · fresh · 4 cans",
        "price": 13,
        "emoji": "🌿",
        "color": "green",
    },
    {
        "id": 5,
        "name": "Build Your Own Pack",
        "kind": "4 cans · choose your flavors",
        "price": 20,
        "emoji": "🥤",
        "color": "berry",
    },
]


def cart_items():
    cart = session.get("cart", {})
    items = []
    total = 0
    for product in products:
        quantity = cart.get(str(product["id"]), 0)
        if quantity > 0:
            item = product.copy()
            item["quantity"] = quantity
            item["line_total"] = quantity * product["price"]
            if product["id"] == 5:
                item["chosen_flavors"] = session.get("pack_flavors", [])
            items.append(item)
            total += item["line_total"]
    return items, total


@app.context_processor
def cart_count():
    return {"cart_count": sum(session.get("cart", {}).values())}


@app.route("/")
def home():
    return render_template("index.html", products=products[:3])


@app.route("/shop")
def shop():
    return render_template("shop.html", products=products)


@app.route("/build-pack", methods=["GET", "POST"])
def build_pack():
    flavors = ["Blood Orange", "Lime & Salt", "Ghia Ginger", "Sumac & Chili"]
    error = None
    if request.method == "POST":
        selected = request.form.getlist("flavors")
        if len(selected) != 4:
            error = "Please choose all 4 flavors for your pack."
        else:
            cart_data = session.get("cart", {})
            cart_data["5"] = cart_data.get("5", 0) + 1
            session["cart"] = cart_data
            session["pack_flavors"] = selected
            return redirect(url_for("cart"))
    return render_template("build_pack.html", flavors=flavors, error=error)


@app.route("/add/<int:product_id>", methods=["POST"])
def add_to_cart(product_id):
    cart = session.get("cart", {})
    key = str(product_id)
    cart[key] = cart.get(key, 0) + 1
    session["cart"] = cart
    return redirect(request.referrer or url_for("shop"))


@app.route("/cart", methods=["GET", "POST"])
def cart():
    if request.method == "POST":
        cart_data = session.get("cart", {})
        product_id = request.form.get("product_id")
        action = request.form.get("action")
        if product_id in cart_data:
            if action == "remove":
                cart_data.pop(product_id)
            elif action == "plus":
                cart_data[product_id] += 1
            elif action == "minus":
                cart_data[product_id] -= 1
                if cart_data[product_id] <= 0:
                    cart_data.pop(product_id)
        session["cart"] = cart_data
        return redirect(url_for("cart"))

    items, total = cart_items()
    return render_template("cart.html", items=items, total=total)


@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    items, total = cart_items()
    message = None
    if request.method == "POST" and items:
        session["cart"] = {}
        session.pop("pack_flavors", None)
        message = "Thanks! Your sample order has been placed."
        items, total = [], 0
    return render_template("checkout.html", items=items, total=total, message=message)


if __name__ == "__main__":
    app.run(debug=True)
