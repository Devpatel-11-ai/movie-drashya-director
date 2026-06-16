from django.urls import reverse
def test_health_api(client):
    r=client.get(reverse("api:health")); assert r.status_code==200
