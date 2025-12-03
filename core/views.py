from rest_framework import viewsets
from .models import MapPoint, Submission, Team, Challenge
from .serializers import MapPointSerializer, SubmissionSerializer, TeamSerializer, ChallengeSerializer
from rest_framework.permissions import IsAuthenticated
from .permissions import IsAdminOrReadOnly
from .models import Vote  
from .serializers import VoteSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Avg
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
#from rest_framework_gis.filters import InBBoxFilter
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser
import easyocr
from django.core.files.storage import default_storage


class TeamViewSet(viewsets.ModelViewSet):
    queryset = Team.objects.all()
    serializer_class = TeamSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=True, methods=['post'])
    def join(self, request, pk=None):
        team = self.get_object()
        user = request.user

        # Si équipe pleine
        if team.members.count() >= 6:
            return Response({"error": "Équipe complète"}, status=400)

        # Si l'utilisateur n'est pas encore dans l'équipe
        if user not in team.members.all():
            team.members.add(user)

            # LA LIGNE QUI MANQUAIT DEPUIS LE DÉBUT
            if team.leader is None:
                team.leader = user
                team.save()

            return Response({"message": "Vous avez rejoint l'équipe ! Vous êtes le leader."})

        return Response({"message": "Vous êtes déjà dans cette équipe"})


class ChallengeViewSet(viewsets.ModelViewSet):
    queryset = Challenge.objects.all()
    serializer_class = ChallengeSerializer
    permission_classes = [IsAuthenticated]


class SubmissionViewSet(viewsets.ModelViewSet):
    queryset = Submission.objects.all()
    serializer_class = SubmissionSerializer
    permission_classes = [IsAuthenticated]



class ChallengeViewSet(viewsets.ModelViewSet):
    queryset = Challenge.objects.all()
    serializer_class = ChallengeSerializer
    permission_classes = [IsAdminOrReadOnly]




class VoteViewSet(viewsets.ModelViewSet):
    queryset = Vote.objects.all()
    serializer_class = VoteSerializer
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializer):
        vote = serializer.save(user=self.request.user)
        # Recalcul moyenne
        avg = vote.submission.votes.aggregate(Avg('score'))['score__avg']

        # Envoi en live à tous les connectés
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            "nuitdelinfo_live",
            {
                "type": "new_vote",
                "submission_id": vote.submission.id,
                "average": round(avg, 2) if avg else 0
            }
        )




class SubmissionViewSet(viewsets.ModelViewSet):
    queryset = Submission.objects.all()
    serializer_class = SubmissionSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=True, methods=['get'])
    def score(self, request, pk=None):
        submission = self.get_object()
        avg_score = submission.votes.aggregate(Avg('score'))['score__avg']
        return Response({'average_score': avg_score})

# 3. views.py


class MapPointViewSet(viewsets.ModelViewSet):
    queryset = MapPoint.objects.all()
    serializer_class = MapPointSerializer
    filterset_fields = ['type_point', 'severity']  # filtres simples qui marchent direct
    permission_classes = [IsAuthenticated]
    
# core/views.py (ajoute juste cette vue)

class OCRView(APIView):
    parser_classes = [MultiPartParser]

    def post(self, request):
        file = request.FILES['image']                # front envoie un fichier "image"
        path = default_storage.save('tmp/'+file.name, file)
        
        reader = easyocr.Reader(['fr','en'], gpu=False)  # français + anglais
        result = reader.readtext(path, detail=0, paragraph=True)
        
        default_storage.delete(path)
        return Response({
            "text": "\n\n".join(result),
            "lines_count": len(result)
        })