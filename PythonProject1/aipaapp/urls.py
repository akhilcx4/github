from pstats import add_callers

from django.urls import path
from . import views

urlpatterns=[
    path('',views.function1,name='fun'),
    path('galaxy',views.function2,name="fun2"),
    path('from',views.add_from,name="fun3"),
]

