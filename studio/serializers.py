from rest_framework import serializers
from studio.models import AgentRun, Character, Movie, Project, Scene

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model=Project
        fields=["id","public_id","title","slug","idea","genre","language","target_audience","status","progress","current_stage","created_at"]
        read_only_fields=["id","public_id","slug","status","progress","current_stage","created_at"]

class MovieSerializer(serializers.ModelSerializer):
    class Meta: model=Movie; fields="__all__"
class CharacterSerializer(serializers.ModelSerializer):
    class Meta: model=Character; fields="__all__"
class SceneSerializer(serializers.ModelSerializer):
    class Meta: model=Scene; fields="__all__"
class AgentRunSerializer(serializers.ModelSerializer):
    agent_name=serializers.CharField(source="agent.name", read_only=True)
    class Meta:
        model=AgentRun
        fields=["id","agent_name","status","output_payload","error_message","token_count","created_at","finished_at"]
