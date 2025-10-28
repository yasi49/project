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
    iframe {
      width: 100%;
      height: 600px;
      border: none;
      margin-top: 30px;
      display: none;
    }
  </style>
</head>
<body>
  <h1>PTCL Duplicate Bill</h1>
  <div class="container">
    <label for="accountId">Account ID:</label>
    <input type="text" id="accountId" placeholder="Enter your Account ID" />

    <label for="phoneNumber">Phone Number:</label>
    <input type="text" id="phoneNumber" placeholder="Enter phone number (without area code)" />

    <button onclick="fetchBill()">Fetch Bill</button>
  </div>

  <iframe id="billFrame"></iframe>

  <script>
    function fetchBill() {
      const accountId = document.getElementById('accountId').value.trim();
      const phoneNumber = document.getElementById('phoneNumber').value.trim();

      if (!accountId || !phoneNumber) {
        alert("Please enter both Account ID and Phone Number!");
        return;
      }

      // PTCL official duplicate bill page
      const url = `https://dbill.ptcl.net.pk/PTCLSearchInvoice.aspx?txtPhoneNo=${encodeURIComponent(phoneNumber)}&txtAccountID=${encodeURIComponent(accountId)}`;

      const iframe = document.getElementById('billFrame');
      iframe.src = url;
      iframe.style.display = "block";
    }
  </script>
</body>
</html>
