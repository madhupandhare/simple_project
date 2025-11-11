from django.urls import reverse, resolve

class TestUrls:
    def test_detail_url(self):
        path = reverse('movie:show', kwargs={'movie_id': 1})
        assert resolve(path).view_name == 'movie:show'
