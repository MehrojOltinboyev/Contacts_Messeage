from django.urls import path
from .views import HomeView, MessagesListView

app_name = 'contacts'

urlpatterns = [
    path('', HomeView.as_view(), name='index'),  # http://127.0.0.1:8000/
    path('xabarlar/', MessagesListView.as_view(), name='messages_list'),  # http://127.0.0.1:8000/xabarlar
]