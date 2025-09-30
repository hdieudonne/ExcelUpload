from django.urls import path
from .views import register_user, login_user, upload_file,list_crimes

urlpatterns = [
    path("register/", register_user, name="register"),
    path("login/", login_user, name="login"),
    path("upload/", upload_file, name="upload_file_api"),
    # path("success/", upload_success_api, name="upload_success_api"),
    path("crimes/", list_crimes, name="list_crimes"),
]
