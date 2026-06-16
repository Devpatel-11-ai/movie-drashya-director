from django.urls import path
from accounts import views
app_name="accounts"
urlpatterns=[
    path("register/", views.RegisterView.as_view(), name="register"),
    path("login/", views.MovieLoginView.as_view(), name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("settings/", views.AccountSettingsView.as_view(), name="settings"),
]
