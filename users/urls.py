from django.urls import path
from users.views import RegisterPageView, LoginPageView, ProfilePageView, ProfileEditPage, LogoutView

app_name = 'users'

urlpatterns = [

    #registratsiya oid
    path('register/', RegisterPageView.as_view(), name='register'),
    path('login/', LoginPageView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    #profilega oid
    path('profile/', ProfilePageView.as_view(), name='profile'),
    path('profile-edit/', ProfileEditPage.as_view(), name='profile_edit'),
]