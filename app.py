from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

products = pd.read_csv(
    "flipkart_com-ecommerce_sample.csv"
)

if "discounted_price" in products.columns:
    products["discounted_price"] = pd.to_numeric(
        products["discounted_price"],
        errors="coerce"
    )
else:
    print("discounted_price column not found")

products = products.dropna(
    subset=["discounted_price"]
)

@app.route("/", methods=["GET", "POST"])
def home():

    recommendations = []

    if request.method == "POST":

        category = request.form["category"]

        budget = float(request.form["budget"])

        filtered = products[
            products["product_category_tree"]
            .str.contains(category, case=False, na=False)
        ]

        filtered = filtered[
            filtered["discounted_price"] <= budget
        ]

        filtered = filtered.head(20)

        recommendations = filtered.to_dict(
            orient="records"
        )

    return render_template(
        "index.html",
        recommendations=recommendations
    )

if __name__ == "__main__":
    app.run(debug=True)