from django.urls import path
from .views import TaskListView,Homeview,Aboutview,contactview,TaskCreateView,TaskUpdateView,TaskDeleteView,UserLoginView,UserLogoutView,SignUpView



urlpatterns=[
    path('task/',TaskListView.as_view(),name="task_list"),

    path("",Homeview.as_view(),name="home"),

    path("about/",Aboutview.as_view(),name="about"),

    path("contact/",contactview.as_view(),name="contact"),

    path('create/',TaskCreateView.as_view(),name='createlist'),

    path("task/<int:pk>/update/",TaskUpdateView.as_view(),name="task_update"),

    path("task/<int:pk>/delete/",TaskDeleteView.as_view(),name="task_delete"),

    path("login/", UserLoginView.as_view(), name="login"),

    path("logout/", UserLogoutView.as_view(), name="logout"),

    path("signup/", SignUpView.as_view(), name="signup"),


    
]