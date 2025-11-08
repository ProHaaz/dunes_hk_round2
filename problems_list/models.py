from django.db import models
from django.contrib.auth.models import User
import problems.models as pb_m
from django.db.models.signals import post_save
import problems.views as pb_v


class Event(models.Model):
    name = models.CharField(max_length=100)
    event_date = models.DateTimeField(null=True, blank=True, default=None)
    start = models.BooleanField(default=False)


class Questions(models.Model):
    user = models.ForeignKey(pb_m.Contestant, on_delete=models.CASCADE)
    qn_no = models.IntegerField()
    is_solved = models.BooleanField(default=False)
    score_given = models.IntegerField(default=0)
    checked = models.BooleanField(default=False)


def create_user_profile(sender, instance, created, **kwargs):
    # Automatically creates a UserProfile on User creation.
    if created:
        for k in range(1,pb_v.no_of_q+1):
            Questions.objects.create(user=instance,qn_no=k)


post_save.connect(create_user_profile, sender=pb_m.Contestant)