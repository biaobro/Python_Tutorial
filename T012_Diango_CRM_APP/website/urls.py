# !/usr/bin/env python3
# _*_ coding:utf-8 _*_
"""
@File               : urls.py
@Project            : T012_Diango_CRM_APP
@CreateTime         : 2026/12/19 21:39
@Author             : biaobro
@Software           : PyCharm
@Last Modify Time   : 2026/12/19 21:39 
@Version            : 1.0
@Description        : None
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    # path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('register/', views.register_user, name='register'),
]

