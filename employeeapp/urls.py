from django.urls import path
# from employeeapp import views
from . import views

from .views import chat_response

urlpatterns = [
    path('homepage/', views.homepage, name="homepage"),
    path('my_profile_page/', views.my_profile_page, name="my_profile_page"),
    path('my_payslip_page/', views.my_payslip_page, name="my_payslip_page"),

    path('contactpage/', views.contactpage, name="contactpage"),
    path('savecontact/', views.savecontact, name="savecontact"),
    path('display_notification/', views.display_notification, name="display_notification"),

    path('user_login_or_register/', views.user_login_or_register, name="user_login_or_register"),
    path('user_logout/', views.user_logout, name="user_logout"),


    path('chatbot/', views.chatbot, name="chatbot"),
    path('chat/', chat_response, name='chat_response')
]