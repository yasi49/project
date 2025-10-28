from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

HTML_TEMPLATE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>PTCL Bill Fetcher</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>
    body {
      font-family: Arial, sans-serif;
      background: #f7f9fa;
      color: #333;
      text-align: center;
      margin: 0;
      padding: 0;
    }
    h1 {
      background: #94AC64;
      color: white;
      padding: 15px 0;
      margin-bottom: 30px;
    }
    .container {
      max-width: 400px;
      margin: auto;
      background: white;
      padding: 30px;
      border-radius: 10px;
      box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
    label {
      display: block;
      text-align: left;
      margin-bottom: 5px;
      font-weight: bold;
    }
    input {
      width: 100%;
      padding: 10px;
      margin-bottom: 20px;
      border: 1px solid #ccc;
      border-radius: 5px;
      font-size: 1em;
    }
    button {
      background-color: #94AC64;
      color: white;
      padding: 10px 20px;
      border: none;
      font-size: 1em;
      border-radius: 5px;
      cursor: pointer;
    }
    button:hover {
      background-color: #7c9555;
    }
  </style>
</head>
<body>
  <h1>PTCL Duplicate Bill</h1>
  <div class="container">
    <form method="POST" action="/fetch" target="_blank">
      <label for="accountId">Account ID:</label>
      <input type="text" id="accountId" name="accountId" placeholder="Enter your Account ID" required>

      <label for="phoneNumber">Phone Number:</label>
      <input type="text" id="phoneNumber" name="phoneNumber" placeholder="Enter phone number (without area code)" required>

      <button type="submit">Fetch Bill</button>
    </form>
  </div>
</body>
</html>
"""

@app.route("/", methods=["GET"])
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route("/fetch", methods=["POST"])
def fetch_bill():
    account_id = request.form.get("accountId", "").strip()
    phone_number = request.form.get("phoneNumber", "").strip()

    if not account_id or not phone_number:
        return "Please provide both Account ID and Phone Number."

    # PTCL bill URL (direct open)
    bill_url = (
        f"https://dbill.ptcl.net.pk/PTCLSearchInvoice.aspx?"
        f"txtPhoneNo={phone_number}&txtAccountID={account_id}"
    )

    # Redirect user directly to PTCL site
    return redirect(bill_url)

if __name__ == "__main__":
    app.run(debug=True)
