from django.contrib import admin
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'student_id', 'college', 'wing', 'room_number', 'phone', 'guardian_phone')
    list_filter = ('wing',)
    search_fields = ('user__username', 'user__first_name', 'user__email', 'student_id', 'college', 'phone', 'room_number')
