from django.contrib import admin
from .models import ExamForm


@admin.register(ExamForm)
class ExamFormAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'student', 'course', 'year', 'phone_number', 'submitted_at')
    list_filter = ('course', 'year', 'submitted_at')
    search_fields = ('full_name', 'student__username', 'phone_number')
    readonly_fields = ('submitted_at',)
