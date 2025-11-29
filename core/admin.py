from django.contrib import admin

from core.models import Team, Challenge, Submission, Vote, MapPoint

# Register your models here.
admin.site.register(Team)
admin.site.register(Challenge)
admin.site.register(Submission)     
admin.site.register(Vote)
admin.site.register(MapPoint)  
     


