from rest_framework import serializers
from .models import Submission, Team, Challenge, Vote, MapPoint

class TeamSerializer(serializers.ModelSerializer):
    class Meta:
        model = Team
        fields = '__all__'



class ChallengeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Challenge
        fields = '__all__'

class SubmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Submission
        fields = '__all__'
        

class VoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vote
      
        # → change to this:
        fields = ['id', 'submission', 'score', 'comment', 'created_at']
        read_only_fields = ['user']   # ← VERY IMPORTANT LINE
        
# 2. serializers.py
class MapPointSerializer(serializers.ModelSerializer):
    class Meta:
        model = MapPoint
        fields = '__all__'
