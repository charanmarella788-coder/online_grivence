from django.urls import path

from . import views

urlpatterns = [path("index.html", views.index, name="index"),
	       path('UserLogin', views.UserLogin, name="UserLogin"),
	       path('UserLoginAction', views.UserLoginAction, name="UserLoginAction"),	
	       path('GovernmentLogin', views.GovernmentLogin, name="GovernmentLogin"),
	       path('GovernmentLoginAction', views.GovernmentLoginAction, name="GovernmentLoginAction"),	
	       path('DeptLogin', views.DeptLogin, name="DeptLogin"),
	       path('DeptLoginAction', views.DeptLoginAction, name="DeptLoginAction"),
	       path('Register', views.Register, name="Register"),
	       path('RegisterAction', views.RegisterAction, name="RegisterAction"),
	       path('ReportGrievance', views.ReportGrievance, name="ReportGrievance"),
	       path('ReportGrievanceeAction', views.ReportGrievanceAction, name="ReportGrievanceAction"),
	       path('ViewGrievanceStatus', views.ViewGrievanceStatus, name="ViewGrievanceStatus"),
	       path('AddDepartment', views.AddDepartment, name="AddDepartment"),	
	       path('AddDepartmentAction', views.AddDepartmentAction, name="AddDepartmentAction"),
	       path('ViewDepartment', views.ViewDepartment, name="ViewDepartment"),
	       path('ViewUserGrievance', views.ViewUserGrievance, name="ViewUserGrievance"),	       
	       path('GrievanceRequest', views.GrievanceRequest, name="GrievanceRequest"),
	       path('UpdateStatus', views.UpdateStatus, name="UpdateStatus"),	
]