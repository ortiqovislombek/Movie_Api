from django.db import models
from django.contrib.auth.models import User






class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Kategoriya nomi")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"
        ordering = ['id']

    def __str__(self):
        return self.name



class Movie(models.Model):
    title = models.CharField(max_length=255, verbose_name="Film nomi")
    description = models.TextField(verbose_name="Tavsif")
    release_date = models.DateField(verbose_name="Chiqqan sanasi")
    
   
    categories = models.ManyToManyField(
        Category, 
        related_name='movies', 
        verbose_name="Kategoriyalar"
    )
    
    duration = models.PositiveIntegerField(null=True, blank=True, verbose_name="Davomiyligi (daqiqa)")
    director = models.CharField(max_length=150, null=True, blank=True, verbose_name="Rejissyor")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Film"
        verbose_name_plural = "Filmlar"
        ordering = ['-release_date']

    def __str__(self):
        return self.title



class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='comments')
    text = models.TextField(verbose_name="Izoh matni")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Izoh"
        verbose_name_plural = "Izohlar"

    def __str__(self):
        return f"{self.user.username} - {self.movie.title[:30]}"



class Rating(models.Model):
    class RatingChoice(models.TextChoices):
        LIKE = 'like', 'Yoqdi'
        DISLIKE = 'dislike', 'Yoqmadi'
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ratings')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='ratings')
    rating = models.CharField(
        max_length=10,
        choices=RatingChoice.choices,
        verbose_name="Baholash"
    )
    
    class Meta:
        unique_together = ('user', 'movie')   
        ordering = ['-id']

