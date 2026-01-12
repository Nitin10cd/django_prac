# from django.urls import path, include
# from . import views
# from rest_framework.routers import DefaultRouter

# # we can also use the view set or the modelviewset , where we can combiblen the two classes in one so it will easy to make the all functionality on the one class
# '''
# for this we have to make the routers
# and have to regster the api views 
# '''

# router  = DefaultRouter()
# router.register('employees', views.EmployeeViewset, basename='employee')

# urlpatterns = [
#     path('students/', views.studentView),
#     path('students/<int:pk>', views.studentDetailView),
    
#     ''' These are the normal classbased views routers '''
#     # path('employee/', views.Employees.as_view()),
#     # path('employee/<int:pk>/',views.EmployeeDetails.as_view())

#     ''' Here this is the router for the viewset '''
#     path('', include(router.urls)),
# ]
 



from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Routers for ViewSets
router = DefaultRouter()
router.register('employees', views.EmployeeViewset, basename='employee')

urlpatterns = [
    # Function-based views
    path('students/', views.studentView),
    path('students/<int:pk>/', views.studentDetailView),

    # ViewSet routes (list, create, retrieve, update, delete)
    path('', include(router.urls)),
    path('blogs/', views.BlogsView.as_view()),
    path('comments/',  views.CommentsView.as_view()),
    path('blogs/<int:pk>/', views.BlogDetailView.as_view()),
    path('comments/<int:pk>/', views.CommentDetailView.as_view()),
]
