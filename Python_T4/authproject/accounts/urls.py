from django.urls import path
from . import views
urlpatterns = [
    path("singup/",views.signup,name='signup'),
    path("login/",views.user_login,name='login'),
    path("logout/",views.custom_logout,name='logout'),
    path("dashboard/",views.dashboard,name='dashboard'),
]