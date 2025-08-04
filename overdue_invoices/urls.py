from django.urls import path
from . import views
from .views import xero_spend_data

urlpatterns = [
    # ...existing code...
    path('api/xero/spend/', xero_spend_data, name='xero_spend_data'),
]