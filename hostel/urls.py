from django.urls import path
from. import views

urlpatterns = [
    path("",views.home_page, name="home_page"),
    path("room/",views.room, name="room"),
    path("facilities/",views.facilities, name="facilities"),
    path("contact/",views.contact, name="contact"),
    path("book/", views.book_room, name="book_room"),
    path("complaint/",views.complaint, name="complaint"),
    path("visitor/",views.visitor, name="visitor"),
    path("payment/",views.payment, name="payment"),

]
