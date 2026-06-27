from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('index2/', views.index2, name='index2'),
    path('about/', views.about, name='about'),
    path('course/', views.course, name='course'),
    path('course-details/', views.course_details, name='course_details'),
    path('instructor/', views.instructor, name='instructor'),
    path('ins-details/', views.ins_details, name='ins_details'),
    path('pricing/', views.pricing, name='pricing'),
    path('faq/', views.faq, name='faq'),
    path('blog/', views.blog, name='blog'),
    path('blog-single/', views.blog_single, name='blog_single'),
    path('contact/', views.contact, name='contact'),
    path('404/', views.error_404, name='error_404'),
    path('thank-you/', views.thank_you, name='thank_you'),
]
