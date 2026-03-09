from django.http import JsonResponse
from django.shortcuts import render
from django.db import connections

from report.models import Clients

# Create your views here.
def client_list(request):
    if request.method == 'GET':
        citizen_clients = Clients.objects.using('citizen').raw('SELECT top 10 ClientRef, ClientName FROM Clients order by ClientName')
        hot96_clients = Clients.objects.using('hot96').raw('SELECT top 10 ClientRef, ClientName FROM Clients order by ClientName')
        return render(request, 'report/client_list.html', {'citizen_clients': citizen_clients, 'hot96_clients': hot96_clients})
    else:
        return render(request, 'report/client_list.html')

def fetch_bookings(db_name: str, booking_date: str):
    with connections[db_name].cursor() as cursor:
        cursor.execute(
            "SELECT sd.ScheduleHour, count(sb.SpotBookingRef) SpotCount "
            "FROM Schedule sd "
            "LEFT OUTER JOIN SpotBookings sb ON sd.ScheduleReference = sb.SpotBookingBreakRef "
            "WHERE CAST(sd.ScheduleDate AS DATE) = %s "
            "GROUP BY sd.ScheduleHour "
            "ORDER BY sd.ScheduleHour",
            [booking_date]
    )
        return dict(cursor.fetchall())

def fetch_booking_details(db_name: str, booking_date: str, booking_hour: int):
    with connections[db_name].cursor() as cursor:
        cursor.execute(
           "Select c.ClientRef, c.ClientName, s.SpotTitle "
             "From  Clients c, Spots s, SpotBookings sb, Schedule sd "
            "Where sb.SpotBookingBreakRef = sd.ScheduleReference "
              "and s.SpotRef  = sb.SpotBookingSpot "
              "and c.ClientRef = s.SpotClient "
              "and sd.ScheduleDate = %s "
              "and sd.ScheduleHour = %s ",
            [booking_date, booking_hour]
        )
        return cursor.fetchall()

def bookings(request):
    # Get date from request parameters or use a default date
    # Process this request:  "GET /report/bookings/?selected_date=2025-07-16

    booking_date = request.GET.get('selected_date') or '2025-05-01'  # Example date, you can make this dynamic based on user input
    stations = ['citizen', 'inooro', 'hot96']
    bookings = {station: fetch_bookings(station, booking_date) for station in stations}

    context = {
        'stations': bookings,
        'hours': range(24),
        'current_date': booking_date,
        }

    return render(request, 'report/booking_schedule.html', context)

def details(request):
    # The request will have parameters like: "GET /bookings/detail/?station=inooro&hour=13&date=2025-10-30 HTTP/1.1" 404 2427
    # Process this request:
    booking_date = request.GET.get('date')
    booking_hour = request.GET.get('hour')
    station = request.GET.get('station')

    if not (booking_date and booking_hour and station):
        return render(request, 'report/booking_details.html', {'error': 'Missing parameters'})

    try:
        booking_hour = int(booking_hour)
    except ValueError:
        return render(request, 'report/booking_details.html', {'error': 'Invalid hour parameter'})

    details = fetch_booking_details(station, booking_date, booking_hour)

    return JsonResponse(list(details), safe=False)  # Return details as JSON for AJAX handling in the frontend






