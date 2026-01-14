from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny

from profile.serializers.profile_serializer import ProfileSerializer
from profile.service.profile_service import ProfileService

class ProfileView(APIView):
    """
    only user can view profile
    """
    #permission_classes = [IsAuthenticated]

    permission_classes = [AllowAny]
    """
    everyone can view profile
    """
    def get(self, request):
        profile = ProfileService().get_my_profile(request.user)
        return Response(ProfileSerializer(profile).data)


    def put(self, request):
        profile = ProfileService().get_my_profile(request.user)

        serializer = ProfileSerializer(
            instance=profile,
            data=request.data,
            partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({"success": True})
