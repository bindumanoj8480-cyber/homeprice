from flask import Flask, render_template, request

app = Flask(__name__)

# Base price per sqft by area (example values)
LOCATION_PRICE = {
    "Whitefield": 6500,
    "Electronic City": 5500,
    "Indiranagar": 12000,
    "Yelahanka": 5000,
    "Marathahalli": 7000
}

@app.route("/", methods=["GET", "POST"])
def index():
    price = None

    if request.method == "POST":
        location = request.form["location"]
        sqft = float(request.form["sqft"])
        bhk = int(request.form["bhk"])
        bath = int(request.form["bath"])

        base_price = LOCATION_PRICE.get(location, 6000)

        # Price calculation logic
        price = sqft * base_price
        price += (bhk - 1) * 500000
        price += (bath - 1) * 300000

        price = round(price / 100000, 2)  # in Lakhs

    return render_template("index.html", price=price)

if __name__ == "__main__":
    app.run(debug=True)
