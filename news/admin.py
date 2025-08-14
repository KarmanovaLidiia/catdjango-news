from django.contrib import admin
from .models import NewsPost

@admin.register(NewsPost)
class NewsPostAdmin(admin.ModelAdmin):
    list_display  = ('title', 'author_name', 'pub_date')
    list_filter   = ('pub_date',)
    search_fields = ('title', 'short_description', 'text', 'author_name')
    date_hierarchy = 'pub_date'
