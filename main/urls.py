from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MovieViewSet, RegisterView,CategoryViewSet,CommentViewSet,RatingViewSet

router = DefaultRouter()
router.register(r"movies", MovieViewSet, basename="movies")
router.register(r"categories", CategoryViewSet, basename="categories")
router.register(r'comments', CommentViewSet, basename='comment')
router.register(r'ratings', RatingViewSet, basename='rating')
urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("", include(router.urls)),
]