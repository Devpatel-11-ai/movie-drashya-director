from django.contrib import admin
from studio.models import (
    ActivityLog,
    Agent,
    AgentRun,
    Character,
    Conversation,
    Dialogue,
    Document,
    Export,
    Memory,
    Message,
    Movie,
    PricingPlan,
    Project,
    Scene,
    Storyboard,
    StudioSettings,
    Upload,
)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display=("title","owner","status","progress","current_stage","created_at"); list_filter=("status","genre","language"); search_fields=("title","owner__email","idea"); prepopulated_fields={"slug":("title",)}

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display=("title","project","runtime_minutes","budget_estimate","imdb_prediction","box_office_prediction"); search_fields=("title","synopsis","project__title")

@admin.register(Character)
class CharacterAdmin(admin.ModelAdmin):
    list_display=("name","project","role","casting_suggestion"); search_fields=("name","role","project__title")

@admin.register(Scene)
class SceneAdmin(admin.ModelAdmin):
    list_display=("number","title","project","location","mood"); list_filter=("mood",); search_fields=("title","description","project__title")

@admin.register(Dialogue)
class DialogueAdmin(admin.ModelAdmin):
    list_display=("scene","character","emotion","beat"); search_fields=("line","character__name")

@admin.register(Storyboard)
class StoryboardAdmin(admin.ModelAdmin): list_display=("scene","frame_number","lens","lighting")
@admin.register(Upload)
class UploadAdmin(admin.ModelAdmin): list_display=("original_name","project","kind","processed","size_bytes","created_at"); list_filter=("kind","processed")
@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin): list_display=("title","upload","chunk_index","embedding_id"); search_fields=("title","text","citation")
@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin): list_display=("title","project","user","created_at")
@admin.register(Message)
class MessageAdmin(admin.ModelAdmin): list_display=("conversation","role","token_count","created_at"); list_filter=("role",); search_fields=("content",)
@admin.register(Agent)
class AgentAdmin(admin.ModelAdmin): list_display=("name","slug","is_active","created_at"); list_filter=("is_active",); search_fields=("name","description","goal"); prepopulated_fields={"slug":("name",)}
@admin.register(AgentRun)
class AgentRunAdmin(admin.ModelAdmin): list_display=("agent","project","status","token_count","started_at","finished_at"); list_filter=("status","agent")
@admin.register(Memory)
class MemoryAdmin(admin.ModelAdmin): list_display=("project","agent","key","importance","created_at")
@admin.register(Export)
class ExportAdmin(admin.ModelAdmin): list_display=("project","format","created_by","created_at"); list_filter=("format",)
@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin): list_display=("action","user","project","ip_address","created_at"); search_fields=("action","message")
@admin.register(StudioSettings)
class StudioSettingsAdmin(admin.ModelAdmin): list_display=("key","is_public","updated_at"); search_fields=("key","description")
@admin.register(PricingPlan)
class PricingPlanAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "price",
        "currency",
        "billing_cycle",
        "is_featured",
        "is_active",
        "sort_order",
    )
    list_filter = ("billing_cycle", "is_featured", "is_active")
    search_fields = ("name", "subtitle", "features")
    list_editable = ("is_featured", "is_active", "sort_order")