from django.urls import path

from globalapp import views

urlpatterns=[
    path('',views.function1,name='fun'),
    path('stud_view',views.student_view,name='stud_view'),
    path('stud_edit/<int:id>',views.student_edit,name='edit'),
    path('coll_view',views.coll_add,name='coll_view'),
    path('stud_delete/<int:id>', views.student_delete, name='delete'),
    path('update/<int:id>',views.college_update,name='update'),
    path('remove/<int:id>',views.function3,name='fun4'),

]


