from django.urls import path
from .views import *


urlpatterns = [
    path('',connection,name="connection"),
    path('home',home,name="home"),
    path('welcom',welcom,name="welcom"),
    path('fields',fields,name="fields"),
    #--------------ENGENEERING #begin path--------------------
    path('engineering_department',engineering_department,name="engineering_department"),
    path('electrical',electrical,name="electrical"),
    path('energetic_system_CLASS',energetic_system_CLASS,name="energetic_system_CLASS"),
    path('energetic_system_HIST_L1',energetic_system_HIST_L1,name="energetic_system_HIST_L1"),
    path('energetic_system_REG_L1',energetic_system_REG_L1,name="energetic_system_REG_L1"),
    path('energetic_system_update_L1/<int:pk>',energetic_system_update_L1,name="energetic_system_update_L1"),
    path('<int:pk>',energetic_system_delete_L1,name="energetic_system_delete_L1"),
    path('create-pdf',pdf_report,name="create-pdf"),

    #--------------ENGENEERING #end path--------------------
]