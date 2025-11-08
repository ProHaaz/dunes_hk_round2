from django.shortcuts import render
from problems.models import Contestant
from django.db.models import Sum
from problems_list.models import Event
from django.utils import timezone
from datetime import timedelta


def countdown_timer(event):

    if event:
        time_remaining = event.event_date - timezone.now()  # Calculate time remaining
        hours = time_remaining.seconds // 3600
        minutes = (time_remaining.seconds % 3600) // 60
        seconds = time_remaining.seconds % 60
        data = {
            'name': event.name,
            'hours': hours,
            'minutes': minutes,
            'seconds': seconds
        }
    else:
        data = {
            'name': "No Event",
            'hours': 0,
            'minutes': 0,
            'seconds': 0
        }
    return data


def index(request):
    leaders = Contestant.objects.alias(
        total_points=Sum('score')
    ).order_by('-score')

    event = Event.objects.first()
    data = countdown_timer(event)

    return render(request,'leaderboard.html',{'leaders':leaders, 'data': data, 'len':range(len(leaders))})