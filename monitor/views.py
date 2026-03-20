from rest_framework import generics, views, status
from rest_framework.response import Response
from .models import Keyword, Flag
from .serializers import KeywordSerializer, FlagSerializer
from .services import run_content_scan

# 1. Endpoint: /keywords/
# ListCreateAPIView automatically handles GET (list all) and POST (create new)
class KeywordListCreateView(generics.ListCreateAPIView):
    queryset = Keyword.objects.all()
    serializer_class = KeywordSerializer

# 2. Endpoint: /flags/
# ListAPIView only handles GET (list all)
class FlagListView(generics.ListAPIView):
    queryset = Flag.objects.all()
    serializer_class = FlagSerializer

# 3. Endpoint: /flags/{id}/
# UpdateAPIView handles PATCH/PUT requests to modify an existing item
class FlagUpdateView(generics.UpdateAPIView):
    queryset = Flag.objects.all()
    serializer_class = FlagSerializer

# 4. Endpoint: /scan/
# Since this is a custom action (running our script), we use a basic APIView
class ScanTriggerView(views.APIView):
    def post(self, request):
        # This calls the "brains" we built in services.py!
        result = run_content_scan() 
        return Response(result, status=status.HTTP_200_OK)