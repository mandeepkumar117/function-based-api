from django.urls import path
from .import views
urlpatterns=[
    # path("stu_info/<int:pk>",views.stu_details,name='name'),
    path('stu_list/',views.stu_list,name='stu_list'),
    path('stu_detail/<int:pk>/',views.stu_details,name='stu_detail')
    
]