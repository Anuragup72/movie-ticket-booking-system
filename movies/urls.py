from django.urls import path
from .views import MovieListCreateView, MovieDetailView
from .views import *
from .views import download_ticket
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('movies/', MovieListCreateView.as_view()),
    path('movies/<int:pk>/', MovieDetailView.as_view()),

    path('theatres/', TheatreListCreateView.as_view()),
    path('theatres/<int:pk>/', TheatreDetailView.as_view()),

    path('shows/', ShowListCreateView.as_view()),
    path('shows/<int:pk>/', ShowDetailView.as_view()),

    path('seats/', SeatListCreateView.as_view()),
    path('seats/<int:pk>/', SeatDetailView.as_view()),

    path('bookings/', BookingCreateView.as_view()),

    path('token/', TokenObtainPairView.as_view()),
    path('token/refresh/', TokenRefreshView.as_view()),
    
    path('ticket/<int:booking_id>/', download_ticket),
]    
