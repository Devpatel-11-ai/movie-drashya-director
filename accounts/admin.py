from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from accounts.models import Profile, User

@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    list_display=("email","full_name","role","is_verified","is_staff","date_joined")
    list_filter=("role","is_verified","is_staff","is_active")
    search_fields=("email","full_name","username","company_name")
    ordering=("email",)
    fieldsets=DjangoUserAdmin.fieldsets+(("Movie Drashya Director Profile",{"fields":("full_name","role","company_name","avatar","is_verified")}),)

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display=("user","preferred_ai_provider","monthly_token_limit","used_tokens_this_month")
    search_fields=("user__email","user__full_name")
