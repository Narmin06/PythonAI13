from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("liked/", views.liked_movies, name="liked_movies"),
    path("recommendations/", views.recommendations, name="recommendations"),
    path("like/<int:movie_id>/", views.toggle_like, name="toggle_like"),
]