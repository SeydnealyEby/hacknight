from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from core.views import MapPointViewSet, SubmissionViewSet, TeamViewSet, ChallengeViewSet, VoteViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from django.conf import settings
from django.conf.urls.static import static


router = routers.DefaultRouter()
router.register(r'teams', TeamViewSet)
router.register(r'challenges', ChallengeViewSet)
router.register(r'submissions', SubmissionViewSet)
router.register(r'votes', VoteViewSet)
# 4. urls.py (ajoute dans le router)
router.register(r'mappoints', MapPointViewSet)



urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    

]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

