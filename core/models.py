from django.db import models
from django.contrib.auth.models import User
# 1. models.py (ajoute ou remplace)


# location = gis_models.PointField(srid=4326)
location_lat = models.DecimalField(max_digits=9, decimal_places=6)
location_lng = models.DecimalField(max_digits=9, decimal_places=6)

class Team(models.Model):
    name = models.CharField(max_length=100)
    institution = models.CharField(max_length=150, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # chef d'équipe
    leader = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='team_leader')

    # membres de l'équipe
    members = models.ManyToManyField(User, related_name='teams', blank=True)


class Challenge(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    sponsor = models.CharField(max_length=150, blank=True)
    deadline = models.DateTimeField(null=True, blank=True)

class Submission(models.Model):
    team = models.ForeignKey(Team, on_delete=models.CASCADE)
    challenge = models.ForeignKey(Challenge, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    github_link = models.URLField(blank=True)

    # fichier du projet (pdf, zip, images…)
    file = models.FileField(upload_to='submissions/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)


class Vote(models.Model):
    submission = models.ForeignKey(Submission, on_delete=models.CASCADE, related_name="votes")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    score = models.IntegerField()  # note sur 10
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('submission', 'user')  # un user vote 1 fois




# core/models.py
class MapPoint(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6)   # ex: 48.8566
    longitude = models.DecimalField(max_digits=9, decimal_places=6)  # ex: 2.3522
    type_point = models.CharField(max_length=50, choices=[
        ('pollution', 'Pollution'), ('dechet', 'Déchet'), ('bateau', 'Bateau'), ('autre', 'Autre')
    ], default='autre')
    severity = models.IntegerField(default=2, choices=[(1,'Faible'),(2,'Moyen'),(3,'Critique')])
    created_by = models.ForeignKey('auth.User', null=True, on_delete=models.SET_NULL)
    created_at = models.DateTimeField(auto_now_add=True)