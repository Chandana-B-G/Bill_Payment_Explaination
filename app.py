from flask import Flask, render_template, request, jsonify
import os
from tools.billing import extract_bill_amount
from llm_agent import call_llm
import razorpay
from dotenv import load_dotenv

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)



load_dotenv(dotenv_path=os.path.join(os.getcwd(), ".env"))

razorpay_client = razorpay.Client(auth=(
    os.getenv("RAZORPAY_KEY_ID"),
    os.getenv("RAZORPAY_KEY_SECRET")
))


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/compare", methods=["POST"])
def compare_bills():
    current = request.files["current"]
    previous = request.files["previous"]

    current_path = os.path.join(UPLOAD_FOLDER, current.filename)
    previous_path = os.path.join(UPLOAD_FOLDER, previous.filename)

    current.save(current_path)
    previous.save(previous_path)

    curr_amount, _ = extract_bill_amount(current_path)
    prev_amount, _ = extract_bill_amount(previous_path)

    diff = curr_amount - prev_amount

    return jsonify({
    "current_bill": {
        "month": "May 2024",
        "units": 120,
        "base": 500,
        "energy": 840,
        "tax": 60,
        "late_fee": 100,
        "total": curr_amount,
        "due_date": "25-05-2024"
    },
    "previous_bill": {
        "month": "April 2024",
        "units": 110,
        "energy": 770,
        "tax": 50,
        "late_fee": 0,
        "total": prev_amount
    }
})



@app.route("/explain", methods=["POST"])
def explain_bill():
    try:
        print("✅ /explain endpoint HIT")

        data = request.get_json()
        print("📥 explain payload:", data)

        if not data:
            return jsonify({"error": "No JSON received"}), 400

        prompt = data.get("prompt")
        current = data.get("current")
        previous = data.get("previous")
        difference = data.get("difference")

        if not prompt:
            return jsonify({"error": "Prompt missing"}), 400

        llm_prompt = f"""
You are a billing assistant.

User Question:
{prompt}

Context:
Previous bill: ₹{previous}
Current bill: ₹{current}
Difference: ₹{difference}

Answer in bullet points.
Then add:
Money-Saving Suggestions (3 bullets)
"""

        explanation = call_llm(llm_prompt)

        print("🤖 LLM explanation OK")

        return jsonify({"explanation": explanation})

    except Exception as e:
        print("❌ /explain ERROR:", e)
        return jsonify({"error": str(e)}), 500



@app.route("/create-order", methods=["POST"])
def create_order():
    data = request.json or {}
    print("📥 create-order payload:", data)
    if "amount" not in data:
        return jsonify({"error": "Amount missing"}), 400

    amount = int(data["amount"]) * 100

    order = razorpay_client.order.create({
        "amount": amount,
        "currency": "INR",
        "payment_capture": 1
    })

    return jsonify(order)



@app.route("/pay", methods=["POST"])
def pay():
    method = request.json["method"]
    amount = request.json["amount"]

    return jsonify({
        "status": "success",
        "message": f"₹{amount} payment initiated via {method}"
    })

if __name__ == "__main__":
    app.run(debug=True)
