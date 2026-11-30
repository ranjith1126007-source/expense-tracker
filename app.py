from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, add_transaction, get_transactions, get_summary, delete_transaction
from datetime import date
import logging

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

with app.app_context():
    init_db()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        try:
            title = request.form.get("title", "").strip()
            kind = request.form.get("kind", "")
            amount = float(request.form.get("amount", "0"))
            category = request.form.get("category", "Other").strip() or "Other"
            tx_date = request.form.get("tx_date", str(date.today()))
            if not title or kind not in ("Income", "Expense") or amount <= 0:
                raise ValueError("Enter a title, valid type, and amount greater than zero.")
            add_transaction(title, kind, amount, category, tx_date)
            flash("Transaction added successfully.", "success")
        except (ValueError, TypeError) as exc:
            flash(str(exc) or "Please enter valid details.", "error")
        except Exception:
            app.logger.exception("Unable to add transaction")
            flash("Something went wrong. Please try again.", "error")
        return redirect(url_for("index"))

    transactions = get_transactions()
    summary = get_summary()
    return render_template("index.html", transactions=transactions, summary=summary, today=str(date.today()))

@app.route("/delete/<int:transaction_id>", methods=["POST"])
def delete(transaction_id):
    try:
        delete_transaction(transaction_id)
        flash("Transaction deleted.", "success")
    except Exception:
        app.logger.exception("Unable to delete transaction")
        flash("Could not delete transaction.", "error")
    return redirect(url_for("index"))

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(debug=True)
