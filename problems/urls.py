from django.urls import path,include
from . import views

app_name = 'problems'
urlpatterns = [
    path("<int:q_no>/", views.index, name="q"),
    path("<int:q_no>/runcode/", views.runcode, name='runcode'),
    path("<int:q_no>/submit/", views.submit, name='submit'),
    path("<int:q_no>/save/", views.save_code, name='save'),
    path("admin/", views.track_question, name="track_question"),
    path("admin/<int:q_id>/checked/", views.question_checked, name='check'),
    path("admin/<int:q_id>/reject/", views.reject_ans, name='reject'),
]