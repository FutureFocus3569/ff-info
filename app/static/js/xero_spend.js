fetch('/overdue_invoices/api/xero/spend/')
  .then(response => response.json())
  .then(data => {
    // Display data in your frontend as needed
    console.log('Xero Spend Data:', data);
    document.getElementById('xero-spend').textContent = JSON.stringify(data, null, 2);
  });
