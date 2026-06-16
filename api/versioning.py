from rest_framework.versioning import NamespaceVersioning
class MovieDrashyaVersioning(NamespaceVersioning):
    default_version="v1"; allowed_versions=["v1"]
