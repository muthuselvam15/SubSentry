
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "subsentry-development-key"

# Temporary subscription storage
subscriptions = []


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/add", methods=["POST"])
def add_subscription():

    name = request.form.get("name", "").strip()
    amount = request.form.get("amount", "").strip()
    frequency = request.form.get("frequency", "").strip()

    if not name or not amount or not frequency:
        flash("Please fill in all fields.", "error")
        return redirect(url_for("home"))

    try:
        amount = float(amount)

        if amount <= 0:
            raise ValueError

    except ValueError:
        flash("Enter a valid amount greater than zero.", "error")
        return redirect(url_for("home"))

    if frequency not in ["monthly", "yearly"]:
        flash("Please select a valid billing frequency.", "error")
        return redirect(url_for("home"))

    subscription = {
        "id": max(
            (item["id"] for item in subscriptions),
            default=0
        ) + 1,
        "name": name,
        "amount": amount,
        "frequency": frequency
    }

    subscriptions.append(subscription)

    flash("Subscription added successfully!", "success")

    return redirect(url_for("summary"))


@app.route("/delete/<int:subscription_id>", methods=["POST"])
def delete_subscription(subscription_id):

    global subscriptions

    original_count = len(subscriptions)

    subscriptions = [
        item for item in subscriptions
        if item["id"] != subscription_id
    ]

    if len(subscriptions) < original_count:
        flash("Subscription removed successfully!", "success")
    else:
        flash("Subscription not found.", "error")

    return redirect(url_for("summary"))


@app.route("/summary")
def summary():

    monthly_total = sum(
        item["amount"] if item["frequency"] == "monthly"
        else item["amount"] / 12
        for item in subscriptions
    )

    annual_total = monthly_total * 12

    expensive_subscriptions = [
        item for item in subscriptions
        if (
            item["amount"] if item["frequency"] == "monthly"
            else item["amount"] / 12
        ) > 500
    ]

    return render_template(
        "result.html",
        subscriptions=subscriptions,
        monthly_total=monthly_total,
        annual_total=annual_total,
        expensive_subscriptions=expensive_subscriptions
    )


if __name__ == "__main__":
    app.run(debug=True)
