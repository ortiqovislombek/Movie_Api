from django.contrib import admin

from .models import Category,Comment,Movie,Rating


admin.site.register(Category)
admin.site.register(Comment)
admin.site.register(Movie)
admin.site.register(Rating)


