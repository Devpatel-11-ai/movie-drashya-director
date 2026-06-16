from __future__ import annotations
from django.conf import settings
from django.db import models
from django.utils import timezone
from core.models import SoftDeleteModel, TimeStampedModel

class Project(TimeStampedModel, SoftDeleteModel):
    class Status(models.TextChoices):
        DRAFT="draft","Draft"; GENERATING="generating","Generating"; READY="ready","Ready"; ARCHIVED="archived","Archived"
    owner=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="projects")
    title=models.CharField(max_length=180,db_index=True)
    slug=models.SlugField(max_length=220,db_index=True)
    logline=models.CharField(max_length=280,blank=True)
    idea=models.TextField()
    genre=models.CharField(max_length=80,blank=True)
    language=models.CharField(max_length=40,default="English")
    target_audience=models.CharField(max_length=160,blank=True)
    status=models.CharField(max_length=20,choices=Status.choices,default=Status.DRAFT,db_index=True)
    current_stage=models.CharField(max_length=80,blank=True)
    progress=models.PositiveSmallIntegerField(default=0)
    metadata=models.JSONField(default=dict,blank=True)
    class Meta:
        unique_together=("owner","slug"); indexes=[models.Index(fields=["owner","status"]),models.Index(fields=["slug"])]
    def __str__(self): return self.title

class Movie(TimeStampedModel):
    project=models.OneToOneField(Project,on_delete=models.CASCADE,related_name="movie")
    title=models.CharField(max_length=180); synopsis=models.TextField(blank=True); treatment=models.TextField(blank=True)
    theme=models.CharField(max_length=200,blank=True); tone=models.CharField(max_length=120,blank=True)
    runtime_minutes=models.PositiveSmallIntegerField(default=120)
    budget_estimate=models.DecimalField(max_digits=14,decimal_places=2,default=0)
    imdb_prediction=models.DecimalField(max_digits=3,decimal_places=1,default=0)
    rotten_tomatoes_prediction=models.PositiveSmallIntegerField(default=0)
    box_office_prediction=models.DecimalField(max_digits=14,decimal_places=2,default=0)
    production_package=models.JSONField(default=dict,blank=True)
    def __str__(self): return self.title

class Character(TimeStampedModel):
    project=models.ForeignKey(Project,on_delete=models.CASCADE,related_name="characters")
    name=models.CharField(max_length=120); role=models.CharField(max_length=80,blank=True); age_range=models.CharField(max_length=40,blank=True)
    personality=models.TextField(blank=True); backstory=models.TextField(blank=True); arc=models.TextField(blank=True)
    visual_prompt=models.TextField(blank=True); casting_suggestion=models.CharField(max_length=160,blank=True)
    class Meta: indexes=[models.Index(fields=["project","name"])]
    def __str__(self): return self.name

class Scene(TimeStampedModel):
    project=models.ForeignKey(Project,on_delete=models.CASCADE,related_name="scenes")
    number=models.PositiveIntegerField(); title=models.CharField(max_length=180); location=models.CharField(max_length=180,blank=True)
    time_of_day=models.CharField(max_length=60,blank=True); description=models.TextField(); camera_angles=models.TextField(blank=True)
    mood=models.CharField(max_length=120,blank=True); estimated_duration_seconds=models.PositiveIntegerField(default=120)
    class Meta:
        ordering=("number",); unique_together=("project","number"); indexes=[models.Index(fields=["project","number"])]
    def __str__(self): return f"{self.number}. {self.title}"

class Dialogue(TimeStampedModel):
    scene=models.ForeignKey(Scene,on_delete=models.CASCADE,related_name="dialogues")
    character=models.ForeignKey(Character,on_delete=models.SET_NULL,null=True,blank=True,related_name="dialogues")
    line=models.TextField(); emotion=models.CharField(max_length=80,blank=True); beat=models.PositiveIntegerField(default=1)
    class Meta: ordering=("scene__number","beat")
    def __str__(self): return self.line[:80]

class Storyboard(TimeStampedModel):
    scene=models.ForeignKey(Scene,on_delete=models.CASCADE,related_name="storyboards")
    frame_number=models.PositiveIntegerField(); image_prompt=models.TextField(); composition=models.TextField(blank=True)
    lens=models.CharField(max_length=80,blank=True); lighting=models.CharField(max_length=120,blank=True)
    class Meta: ordering=("scene__number","frame_number"); unique_together=("scene","frame_number")

class Upload(TimeStampedModel):
    class Kind(models.TextChoices):
        PDF="pdf","PDF"; DOCX="docx","DOCX"; TXT="txt","Text"; IMAGE="image","Image"; AUDIO="audio","Audio"; OTHER="other","Other"
    project=models.ForeignKey(Project,on_delete=models.CASCADE,related_name="uploads")
    uploaded_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="studio_uploads")
    file=models.FileField(upload_to="uploads/%Y/%m/%d/"); original_name=models.CharField(max_length=255)
    kind=models.CharField(max_length=20,choices=Kind.choices,default=Kind.OTHER); size_bytes=models.PositiveBigIntegerField(default=0)
    checksum=models.CharField(max_length=64,blank=True,db_index=True); processed=models.BooleanField(default=False,db_index=True); error_message=models.TextField(blank=True)
    def __str__(self): return self.original_name

class Document(TimeStampedModel):
    upload=models.ForeignKey(Upload,on_delete=models.CASCADE,related_name="documents")
    title=models.CharField(max_length=255); text=models.TextField(); chunk_index=models.PositiveIntegerField(default=0)
    embedding_id=models.CharField(max_length=255,blank=True,db_index=True); citation=models.CharField(max_length=255,blank=True)
    class Meta: indexes=[models.Index(fields=["upload","chunk_index"])]

class Conversation(TimeStampedModel):
    project=models.ForeignKey(Project,on_delete=models.CASCADE,related_name="conversations")
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="studio_conversations")
    title=models.CharField(max_length=180,default="Production Conversation")
    def __str__(self): return self.title

class Message(TimeStampedModel):
    class Role(models.TextChoices):
        USER="user","User"; ASSISTANT="assistant","Assistant"; SYSTEM="system","System"; AGENT="agent","Agent"
    conversation=models.ForeignKey(Conversation,on_delete=models.CASCADE,related_name="messages")
    role=models.CharField(max_length=20,choices=Role.choices); content=models.TextField(); metadata=models.JSONField(default=dict,blank=True)
    token_count=models.PositiveIntegerField(default=0)
    class Meta: ordering=("created_at",)

class Agent(TimeStampedModel):
    name=models.CharField(max_length=120,unique=True); slug=models.SlugField(max_length=140,unique=True)
    description=models.TextField(); system_prompt=models.TextField(); goal=models.TextField()
    output_schema=models.JSONField(default=dict,blank=True); tools=models.JSONField(default=list,blank=True); is_active=models.BooleanField(default=True,db_index=True)
    def __str__(self): return self.name

class AgentRun(TimeStampedModel):
    class Status(models.TextChoices):
        QUEUED="queued","Queued"; RUNNING="running","Running"; SUCCESS="success","Success"; FAILED="failed","Failed"
    project=models.ForeignKey(Project,on_delete=models.CASCADE,related_name="agent_runs")
    agent=models.ForeignKey(Agent,on_delete=models.PROTECT,related_name="runs")
    status=models.CharField(max_length=20,choices=Status.choices,default=Status.QUEUED)
    input_payload=models.JSONField(default=dict,blank=True); output_payload=models.JSONField(default=dict,blank=True); error_message=models.TextField(blank=True)
    started_at=models.DateTimeField(null=True,blank=True); finished_at=models.DateTimeField(null=True,blank=True); token_count=models.PositiveIntegerField(default=0)
    def mark_running(self): self.status=self.Status.RUNNING; self.started_at=timezone.now(); self.save(update_fields=["status","started_at","updated_at"])
    def mark_success(self, output): self.status=self.Status.SUCCESS; self.output_payload=output; self.finished_at=timezone.now(); self.save(update_fields=["status","output_payload","finished_at","updated_at","token_count"])

class Memory(TimeStampedModel):
    project=models.ForeignKey(Project,on_delete=models.CASCADE,related_name="memories")
    agent=models.ForeignKey(Agent,on_delete=models.SET_NULL,null=True,blank=True,related_name="memories")
    key=models.CharField(max_length=140); value=models.JSONField(default=dict); importance=models.PositiveSmallIntegerField(default=5)
    class Meta: unique_together=("project","agent","key"); indexes=[models.Index(fields=["project","key"])]

class Export(TimeStampedModel):
    class Format(models.TextChoices):
        PDF="pdf","PDF"; DOCX="docx","DOCX"; MARKDOWN="markdown","Markdown"; JSON="json","JSON"
    project=models.ForeignKey(Project,on_delete=models.CASCADE,related_name="exports")
    created_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="exports")
    format=models.CharField(max_length=20,choices=Format.choices); file=models.FileField(upload_to="exports/%Y/%m/%d/",blank=True)
    metadata=models.JSONField(default=dict,blank=True)

class ActivityLog(TimeStampedModel):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.SET_NULL,null=True,blank=True,related_name="activity_logs")
    project=models.ForeignKey(Project,on_delete=models.SET_NULL,null=True,blank=True,related_name="activity_logs")
    action=models.CharField(max_length=160,db_index=True); message=models.TextField(blank=True); metadata=models.JSONField(default=dict,blank=True)
    ip_address=models.GenericIPAddressField(null=True,blank=True)

class StudioSettings(TimeStampedModel):
    key=models.CharField(max_length=120,unique=True); value=models.JSONField(default=dict); description=models.TextField(blank=True); is_public=models.BooleanField(default=False)
    class Meta: verbose_name="Studio Setting"; verbose_name_plural="Studio Settings"
    def __str__(self): return self.key

class PricingPlan(TimeStampedModel):
    class BillingCycle(models.TextChoices):
        MONTHLY = "monthly", "Monthly"
        YEARLY = "yearly", "Yearly"
        ONE_TIME = "one_time", "One Time"
        CUSTOM = "custom", "Custom"

    name = models.CharField(max_length=80)
    subtitle = models.CharField(max_length=160, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    currency = models.CharField(max_length=12, default="$")
    billing_cycle = models.CharField(
        max_length=20,
        choices=BillingCycle.choices,
        default=BillingCycle.MONTHLY,
    )
    features = models.TextField(
        help_text="Write one feature per line. Example: 10 AI movie projects"
    )
    cta_text = models.CharField(max_length=80, default="Get Started")
    cta_url = models.CharField(max_length=255, default="/studio/new/")
    badge = models.CharField(max_length=60, blank=True)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ("sort_order", "price")
        indexes = [
            models.Index(fields=["is_active", "sort_order"]),
            models.Index(fields=["is_featured"]),
        ]

    def __str__(self):
        return self.name