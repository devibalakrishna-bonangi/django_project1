from django.urls import path
from .views import home,Contact,About   # correct import

urlpatterns = [
    path("", home, name="home"),
    path("contact/",Contact),
    path("about/",About),# call the correct function
]

