from rest_framework import viewsets
from .models import Post
from .serializers import PostSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
import requests

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer


@api_view(['POST'])
def import_from_api(request):
    url = "https://jsonplaceholder.typicode.com/posts"
    r = requests.get(url)
    data = r.json()

    created = 0
    for item in data:
        if Post.objects.filter(external_id=item['id']).exists():
            continue

        Post.objects.create(
            title=item['title'],
            body=item['body'],
            external_id=item['id']
        )
        created += 1

    return Response({"imported": created})


from django.shortcuts import render

def dashboard(request):
    return render(request, "dashboard.html")
