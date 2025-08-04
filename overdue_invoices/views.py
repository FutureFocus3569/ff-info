from django.http import JsonResponse
from django.conf import settings
import requests

def xero_spend_data(request):
    # Replace with your actual access token retrieval logic
    access_token = 'YOUR_XERO_ACCESS_TOKEN'
    tenant_id = settings.XERO_TENANT_ID

    url = "https://api.xero.com/api.xro/2.0/Reports/ProfitAndLoss"
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Xero-tenant-id": tenant_id,
        "Accept": "application/json"
    }
    response = requests.get(url, headers=headers)
    data = response.json()
    return JsonResponse(data)