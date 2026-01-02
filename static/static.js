console.log("✅ script.js loaded");

let billData = {};
let finalAmount = 0;

/* ---------- IMAGE PREVIEW ---------- */
document.addEventListener("DOMContentLoaded", () => {
  document.getElementById("current").onchange =
    e => preview(e.target, "currentPreview");

  document.getElementById("previous").onchange =
    e => preview(e.target, "previousPreview");
});

function preview(input, imgId) {
  if (input.files[0]) {
    document.getElementById(imgId).src =
      URL.createObjectURL(input.files[0]);
  }
}

/* ---------- COMPARE BILLS ---------- */
function compare() {
  console.log("➡️ Compare clicked");

  const current = document.getElementById("current").files[0];
  const previous = document.getElementById("previous").files[0];

  if (!current || !previous) {
    alert("Please upload both bills");
    return;
  }

  const fd = new FormData();
  fd.append("current", current);
  fd.append("previous", previous);

  fetch("/compare", {
    method: "POST",
    body: fd
  })
    .then(res => res.json())
    .then(data => {
      billData = data;
      finalAmount = Number(data.current_bill.total);




      // ✅ SHOW SUMMARY
      const summaryDiv = document.getElementById("summary");
      summaryDiv.style.display = "block";
summaryDiv.innerHTML = `
<h2>Bill Explanation & Comparison</h2>
<p>Hello! Here’s a breakdown of your electricity bill for May 2024:</p>

<h3>📌 Current Bill Summary (May 2024)</h3>
<p>Units Consumed: ${data.current_bill.units} units</p>
<p>Base Charge: ₹${data.current_bill.base}</p>
<p>Energy Charges: ₹${data.current_bill.energy}</p>
<p>Tax: ₹${data.current_bill.tax}</p>
<p>Late Fee: ₹${data.current_bill.late_fee}</p>
<p><b>Total Amount Due: ₹${data.current_bill.total}</b></p>
<p>Due Date: ${data.current_bill.due_date}</p>

<h3>📊 Comparison with Previous Bill</h3>
<table border="1" cellpadding="8">
<tr>
  <th>Item</th>
  <th>April 2024</th>
  <th>May 2024</th>
  <th>Change</th>
</tr>
<tr>
  <td>Units Used</td>
  <td>${data.previous_bill.units}</td>
  <td>${data.current_bill.units}</td>
  <td>+${data.current_bill.units - data.previous_bill.units}</td>
</tr>
<tr>
  <td>Energy Charges</td>
  <td>₹${data.previous_bill.energy}</td>
  <td>₹${data.current_bill.energy}</td>
  <td>₹${data.current_bill.energy - data.previous_bill.energy}</td>
</tr>
<tr>
  <td>Late Fee</td>
  <td>₹${data.previous_bill.late_fee}</td>
  <td>₹${data.current_bill.late_fee}</td>
  <td>₹${data.current_bill.late_fee}</td>
</tr>
<tr>
  <td><b>Total</b></td>
  <td><b>₹${data.previous_bill.total}</b></td>
  <td><b>₹${data.current_bill.total}</b></td>
  <td><b>₹${data.current_bill.total - data.previous_bill.total}</b></td>
</tr>
</table>
`;


      // ✅ SHOW PROMPT
      document.getElementById("promptSection").style.display = "block";
          // ✅ ENABLE PAY BUTTON AFTER SUCCESSFUL COMPARE
      document.getElementById("payBtn").disabled = false;
    })
    .catch(err => {
      console.error("❌ Compare failed:", err);
      alert("Compare failed. Please try again.");
    });
}

/* ---------- AI EXPLANATION ---------- */
function explainBill() {
  const prompt = document.getElementById("userPrompt").value.trim();

  if (!prompt) {
    alert("Please enter a question");
    return;
  }

  fetch("/explain", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      prompt: prompt,
      current: billData.current_amount,
      previous: billData.previous_amount,
      difference: billData.difference
    })
  })
    .then(res => res.json())
    .then(data => {
      const explanationDiv = document.getElementById("explanation");
      explanationDiv.style.display = "block";

      // ✅ POINT-WISE EXPLANATION
     const userQuestion = document.getElementById("userPrompt").value;

explanationDiv.innerHTML = `
<h3>${userQuestion}</h3>
<div style="white-space: pre-line; line-height: 1.6;">
${data.explanation}
</div>
`;


      // ✅ SHOW PAYMENT
      document.getElementById("paymentSection").style.display = "block";
    })
    .catch(err => {
      console.error("❌ Explain failed:", err);
      alert("Failed to get explanation.");
    });
}

/* ---------- PAYMENT (RAZORPAY) ---------- */
function pay() {
  console.log("💰 finalAmount before payment:", finalAmount);

  if (!finalAmount || isNaN(finalAmount)) {
    alert("Invalid payment amount. Please compare bills first.");
    return;
  }
  const payload = {
    amount: finalAmount
  };

  console.log("📤 sending payload:", payload);
  fetch("/create-order", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ amount: finalAmount })
  })
    .then(res => res.json())
    .then(order => {
      if (order.error) {
        alert(order.error);
        return;
      }

      var options = {
        key: "rzp_test_Rz5o1RXGUknIiQ",
        amount: order.amount,
        currency: "INR",
        name: "Bill Payment System",
        description: "Electricity Bill Payment",
        order_id: order.id,

        handler: function (response) {
          alert("✅ Payment Successful!");
          console.log(response);
        },

        theme: { color: "#4f46e5" }
      };

      new Razorpay(options).open();
    });
}

