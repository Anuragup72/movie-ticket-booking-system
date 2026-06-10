from rest_framework import generics
from .models import Movie, Theatre, Show, Seat, Booking
from .serializers import MovieSerializer, TheatreSerializer, ShowSerializer, SeatSerializer, BookingSerializer

from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import SessionAuthentication

from django.http import HttpResponse
from reportlab.pdfgen import canvas


class MovieListCreateView(generics.ListCreateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

class MovieDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

#Theater

from rest_framework import generics
from .models import Movie, Theatre
from .serializers import MovieSerializer, TheatreSerializer

class TheatreListCreateView(generics.ListCreateAPIView):
    queryset = Theatre.objects.all()
    serializer_class = TheatreSerializer

class TheatreDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Theatre.objects.all()
    serializer_class = TheatreSerializer   

#show 
class ShowListCreateView(generics.ListCreateAPIView):
    queryset = Show.objects.all()
    serializer_class = ShowSerializer


class ShowDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Show.objects.all()
    serializer_class = ShowSerializer  

#Seat
class SeatListCreateView(generics.ListCreateAPIView):
    queryset = Seat.objects.all()
    serializer_class = SeatSerializer


class SeatDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Seat.objects.all()
    serializer_class = SeatSerializer

#Booking
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class BookingCreateView(APIView):
    permission_classes = [IsAuthenticated]


    def post(self, request):

        seat_id = request.data.get("seat")

        try:
            seat = Seat.objects.get(id=seat_id)
        except Seat.DoesNotExist:
            return Response(
                {"error": "Seat not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        if seat.status == "booked":
            return Response(
                {"error": "Seat already booked"},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = BookingSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            seat.status = "booked"
            seat.save()

            return Response(
                {
                    "message": "Booking Successful",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )   

def download_ticket(request, booking_id):

    booking = Booking.objects.get(id=booking_id)

    response = HttpResponse(
        content_type='application/pdf'
    )

    response['Content-Disposition'] = (
        f'attachment; filename=ticket_{booking_id}.pdf'
    )

    p = canvas.Canvas(response)

    p.setFont("Helvetica-Bold", 16)
    p.drawString(100, 800, "Movie Ticket")

    p.setFont("Helvetica", 12)

    p.drawString(100, 760,
                 f"User: {booking.user_name}")

    p.drawString(100, 730,
                 f"Movie: {booking.show.movie.title}")

    p.drawString(100, 700,
                 f"Theatre: {booking.show.theatre.name}")

    p.drawString(100, 670,
                 f"Seat: {booking.seat.seat_number}")

    p.drawString(100, 640,
                 f"Amount: Rs {booking.total_amount}")

    p.drawString(100, 610,
                 f"Date: {booking.show.show_date}")

    p.drawString(100, 580,
                 f"Time: {booking.show.show_time}")

    p.save()

    return response    
