from rest_framework import serializers
from .models import Movie, Theatre, Show, Seat, Booking

class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__'

class TheatreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Theatre
        fields = '__all__'

class ShowSerializer(serializers.ModelSerializer):

    movie_name = serializers.CharField(
        source='movie.title',
        read_only=True
    )

    theatre_name = serializers.CharField(
        source='theatre.name',
        read_only=True
    )

    class Meta:
        model = Show
        fields = '__all__'  

#Seat

class SeatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Seat
        fields = '__all__'  
#Booking
class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'                            