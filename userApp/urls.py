from django.urls import path
from .views import  SignupView,profileview, editprofileview, allUsersview

urlpatterns =[
    path('signup', SignupView.as_view(), name='signup'),
    path('profile/<int:id>/', profileview,  name='profile'),
    path('edit-profile/<int:id>/', editprofileview, name='edit-profile'),
    path('all-users/', allUsersview, name='all-users'),
]