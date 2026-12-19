from django.urls import path
from  . import views

urlpatterns = [
      path('',views.home, name = 'home'),
      path('content/',views.content, name = 'content'),
      path('contactus/',views.contactus, name = 'contactus'),
      path('aboutus/',views.aboutus, name ='aboutus'),
      path('faq/',views.faq, name = 'faq'),
]
