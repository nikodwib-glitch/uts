from django.contrib import admin
from .models import Profile, Education, Skill, Project, Experience, Certificate, ContactMessage

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "role", "major")

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "created_at")
    readonly_fields = ("name", "email", "message", "created_at")

admin.site.register([Education, Skill, Project, Experience, Certificate])
