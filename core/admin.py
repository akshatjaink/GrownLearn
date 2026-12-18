from django.contrib import admin
from .models import NewsAndEvents


class NewsAndEventsAdmin(admin.ModelAdmin):
    list_display = ["title", "posted_as", "upload_time", "updated_date"]
    list_filter = ["posted_as"]
    search_fields = ["title", "summary"]


admin.site.register(NewsAndEvents, NewsAndEventsAdmin)
