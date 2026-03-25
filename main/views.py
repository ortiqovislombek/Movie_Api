from rest_framework.views import APIView
from rest_framework.generics import CreateAPIView
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly,IsAdminUser,AllowAny
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer
from rest_framework.pagination import PageNumberPagination
from rest_framework import filters



from .models import Movie,Category,Comment,Rating
from .serializers import MovieSerializer, MovieDetailSerializer,CategorySerializer,CommentSerializer,RatingSerializer



class RegisterView(CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


class DefaultPagination(PageNumberPagination):
    page_size = 4
    page_size_query_param = 'page_size'
    max_page_size = 30



class MovieViewSet(ModelViewSet):
    queryset = Movie.objects.all()
    
    pagination_class = DefaultPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    
    search_fields = ["title", "description"]
    ordering_fields = ["release_date", "title", "id"]

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]     
        return [IsAdminUser()]

    def get_serializer_class(self):
        if self.action == "retrieve":
            return MovieDetailSerializer
        return MovieSerializer

class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
  
    pagination_class = DefaultPagination  
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['id', 'name']
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        return [IsAdminUser()]
    
    
class CommentViewSet(ModelViewSet):
    queryset=Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    pagination_class = DefaultPagination

    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['text']
    ordering_fields = ['created_at', 'id']
    
    def get_queryset(self):
        movie_id = self.request.query_params.get('movie')  
        if movie_id:
            return Comment.objects.filter(movie_id=movie_id).order_by('-created_at')
        return Comment.objects.all().order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        
        
class RatingViewSet(ModelViewSet):
    serializer_class = RatingSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    pagination_class = DefaultPagination
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['id']
    def get_queryset(self):
        movie_id = self.request.query_params.get('movie')
        if movie_id:
            return Rating.objects.filter(movie_id=movie_id)
        return Rating.objects.all()
    
    def create(self, request, *args, **kwargs):
        
        movie_id = request.data.get('movie')
        user = request.user
        
        try:
            rating = Rating.objects.get(user=user, movie_id=movie_id)
            
            serializer = self.get_serializer(rating, data=request.data, partial=True)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Rating.DoesNotExist:
            
            return super().create(request, *args, **kwargs)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
 

        