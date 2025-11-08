from django.db import models
from django.contrib.postgres.fields import ArrayField
from django.contrib.auth.models import User
from django.db.models.signals import post_save

# Create your models here.


class Contestant(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
    score = models.IntegerField(default=0)
    questionsAnswered = ArrayField(models.BooleanField(default=False), size=10)


class UserCode(models.Model):
    user = models.ForeignKey(Contestant, on_delete=models.CASCADE)
    qn_no = models.IntegerField()
    code = models.CharField()


def create_user_profile(sender, instance, created, **kwargs):
    # Automatically creates a UserProfile on User creation.
    if created:
        Contestant.objects.create(user=instance,score=0,questionsAnswered=[0,0,0,0,0,0,0,0,0,0])


post_save.connect(create_user_profile, sender=User)