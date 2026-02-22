from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class MyUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('SmartPrep Info', {'fields': ('bonus', 'allowed_attempts')}),
    )
    list_display = UserAdmin.list_display + ('bonus', 'allowed_attempts')