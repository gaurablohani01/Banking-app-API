from django.urls import path
from . import views

urlpatterns = [
    path('transfer-money/', views.TransferView.as_view(), name="transfer-money"),

]

