from rest_framework import serializers
from accounts.models import Profile, User

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model=Profile
        fields=["bio","website","location","preferred_ai_provider","monthly_token_limit","used_tokens_this_month"]

class UserSerializer(serializers.ModelSerializer):
    profile=ProfileSerializer(read_only=True)
    public_name=serializers.SerializerMethodField()
    class Meta:
        model=User
        fields=["id","public_name","email","full_name","role","company_name","profile"]
        read_only_fields=["id","role"]
    def get_public_name(self, obj): return obj.full_name or obj.username
