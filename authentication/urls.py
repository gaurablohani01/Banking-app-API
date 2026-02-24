from django.urls import path,include
from . import views

urlpatterns = [
    path("register/", views.RegisterClass.as_view(), name="register"),
    path("login/", views.LoginClass.as_view(), name="login"),
    path("", include('transfer_money.urls'), name='transfer_money')

]
