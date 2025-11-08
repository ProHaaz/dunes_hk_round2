from django.shortcuts import render, HttpResponse, redirect
from problems.models import Contestant
from .models import Event, Questions
from django.utils import timezone
from datetime import timedelta

import problems.views as pb_v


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


def waiting(request):
    if request.user.is_authenticated:
        event = Event.objects.first()
        print(event.start)
        return render(request,'waiting.html', {'started': event.start})
    else:
        return redirect('/')

def remove(string):
    ns = ""
    for i in string:
        if not (i.isspace()):
            ns += i
    return ns


def index(request):
    if request.user.is_authenticated:
        event = Event.objects.first()
        currentUser = Contestant.objects.get(pk=request.user.id)

        data = countdown_timer(event)

        qs = []
        for i in range(1,pb_v.no_of_q+1):
            qs.append(Questions.objects.get(user=currentUser,qn_no=i).is_solved)

        q_titles = ['Q1. Find the Maximum Length of Ascending Subsequence',
                    'Q2. Find Minimum Steps to Target in Circular Array',
                    'Q3. Number to English Phrase Converter',
                    'Q4. Compress String',
                    'Q5. Boolean Parenthesization',
                    'Q6. Minimum Swaps to Reach Target String',
                    'Q7. Circular Array Transformation Based on Key',
                    'Q8. Detect Anagram Occurrences in String',
                    'Q9. Days Elapsed Between Two Given Dates',
                    'Q10. Kth Missing Positive Number']

        return render(request, 'problem_list.html', {'qs': qs, 'username': currentUser.user.username, 'score': currentUser.score, 'data': data, 'started': event.start, 'q_titles':q_titles})
    else:
        return redirect('/')


def timer(request):
    if request.user.is_superuser:
        return render(request, 'startTimer.html')
    else:
        return HttpResponse('<h1>You are not authenticated to view this page</h1>')


def start_timer(request):
    event = Event.objects.first()

    if request.user.is_superuser:
        event.event_date = timezone.now() + timedelta(minutes=45
                                                      )
        event.start = True
        event.save()

        return render(request, 'startTimer.html')
    else:
        return HttpResponse('<h1>You are not authenticated to perform this operation</h1>')


def restart_timer(request):
    event = Event.objects.first()

    if request.user.is_superuser:
        event.event_date = timezone.now() + timedelta(hours=1)
        event.save()

        return render(request, 'startTimer.html')
    else:
        return HttpResponse('<h1>You are not authenticated to perform this operation</h1>')


def stop_timer(request):
    event = Event.objects.first()

    if request.user.is_superuser:
        event.start = False
        event.save()

        return render(request, 'startTimer.html')
    else:
        return HttpResponse('<h1>You are not authenticated to perform this operation</h1>')
