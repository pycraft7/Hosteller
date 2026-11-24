
from django.urls import path
from . import views

urlpatterns = [

    # Signup
    path('signup/', views.signup, name='signup'),

    # Login
    path('login/', views.user_login, name='login'),

    # Logout
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),

]
