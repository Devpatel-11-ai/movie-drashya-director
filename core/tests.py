from django.test import SimpleTestCase
from core.utils import safe_slug
class CoreTests(SimpleTestCase):
    def test_slug(self): self.assertEqual(safe_slug("Movie Drashya"), "movie-drashya")
