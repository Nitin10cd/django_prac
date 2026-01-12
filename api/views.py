from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from students.models import Students
from .serializers import StudentSeralizer , EmployeeSeralizer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from employee.models import Employee
from django.http import Http404
from rest_framework import mixins, generics, viewsets
from blogs.models import Blog, Comment
from blogs.serializers import BlogSerializer, CommentSeralizer
# Create your views here.

# THESE ARE THE FUNCTION BASED VIEWS => will make the class based views also

# allowing the type of request we want to add
@api_view(['GET', 'POST'])
def studentView(request):
    if request.method == "GET":
        #get all the data from the student table
        student = Students.objects.all()
        serializer = StudentSeralizer(student, many= True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    # post working 
    elif request.method == "POST":
        serializer = StudentSeralizer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    

@api_view(['GET', 'PUT', 'DELETE'])
def studentDetailView(request,pk):
    try:
        student = Students.objects.get(pk=pk)
    except Students.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == "GET":
        serializer = StudentSeralizer(student)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == "PUT":
        serializer = StudentSeralizer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else: 
             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        student.delete()
        # AFTER DELETING HTTP CODE 204 NO CONTENT
        return Response(status=status.HTTP_204_NO_CONTENT)
    


    

    

# post request 
    
    

    # studentsData = [
    #     {'id': 1, 'name': 'Nitin Saxena', 'class': 'Computer Science and Engineering'},
    #     {'id': 2, 'name': 'Priya Sharma', 'class': 'Electrical Engineering'},
    #     {'id': 3, 'name': 'Rahul Singh', 'class': 'Mechanical Engineering'},
    #     {'id': 4, 'name': 'Sneha Gupta', 'class': 'Civil Engineering'},
    #     {'id': 5, 'name': 'Amit Verma', 'class': 'Information Technology'}
    # ]

    # now we can share the dynamic data from the models
    # studentsData = Students.objects.all()
    # print(studentsData)
    # # manually serializing , serializing means => taking all values in preset and make them list
    # # student_list = list(studentsData.values()) => this is manual way 

    # #passing the serializable value 
    # return JsonResponse(student_list, safe=False)



# CLASS BASED VIEWS => Normal one without the mixins 
#extending the API view from the rest framework
# class Employees(APIView):

# # here it automatically decide which request have to be proceed
#     def get(self, request):
#         employees = Employee.objects.all()
#         serializer = EmployeeSeralizer(employees, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)
    

# # post request
#     def post(self, request):
#         serializer = EmployeeSeralizer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    


# # another class view
# class EmployeeDetails (APIView):

#     def get_object(self, pk):
#         try:
#             employee = Employee.objects.get(pk=pk)
#             return employee
#         except Employee.DoesNotExist:
#             raise Http404


#     def get (self, request, pk):
#         emplyee = self.get_object(pk)
#         serializer = EmployeeSeralizer(emplyee)
#         return Response(serializer.data, status=status.HTTP_200_OK)
    
#     def put (self, request, pk):
#         employee = self.get_object(pk)
#         serializer = EmployeeSeralizer(employee, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_200_OK)
#         return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)
    
    
#     def delete(self, request, pk):
#         employee = self.get_object(pk)
#         employee.delete()
#         return Response(
#             {"message": "Employee deleted successfully"},
#             status=status.HTTP_204_NO_CONTENT
#         )



# # In Django REST Framework (DRF), mixins are small reusable classes that provide common CRUD behavior for your API views.
''' Making again using the mixins'''

# we can use mixins and the genrica api view class for the we dont need to do manual checking it wil all checked by the mixins and the genric api view class 
# # if we use the normal class based view in which we dont use the mixins we have to manually check and give the porper status codes but for t his we dont need to do that 


'''
# these are the mixin way if  making the class based view 
class Employees(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSeralizer

    # get all and post mixins 
    def get(self, request):
        return self.list(request)
    
    def post(self, request):
        return self.create(request)
    


class EmployeeDetails (mixins.RetrieveModelMixin, mixins.DestroyModelMixin, mixins.UpdateModelMixin,generics.GenericAPIView):
    # retrive model mixin for the single employee get
    queryset = Employee.objects.all()
    serializer_class = EmployeeSeralizer

    # here we can escape the thing of writing the manual code 
    def get(self, request, pk):
        return self.retrieve(request, pk)
    
    # for the update model mixin 
    def put(self, request, pk):
        return self.update(request, pk)
    
    def delete (self, request, pk):
        return self.destroy(request,pk)
    



# we have another way like Genrics only view classes => Genric classes for making the common api api views 
'''

# her weare using the genrics views 
#here view use the ListAPIVIew which give the data

#Genrics
#here we can use these tow differently => generics.ListAPIView, generics.CreateAPIView but we can also use the comnbined way 
# class Employees(generics.ListCreateAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSeralizer

# #Genrics
# # these are the spcefic detail finding class views => generics.RetrieveAPIView, generics.UpdateAPIView, generics.DestroyAPIView , but we can also use the simple one => 
# class EmployeeDetails(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSeralizer
#     lookup_field = 'pk'



''' Now see the viewset in which we can make the one class for the all functionality instead of making the two diff classes '''


class EmployeeViewset(viewsets.ViewSet):

    # GET /employees/   → List all employees
    def list(self, request):
        queryset = Employee.objects.all()
        serializer = EmployeeSeralizer(queryset, many=True)
        return Response(serializer.data)

    # POST /employees/  → Create new employee
    def create(self, request):
        serializer = EmployeeSeralizer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # GET /employees/<pk>/  → Retrieve one employee
    def retrieve(self, request, pk=None):
        employee = get_object_or_404(Employee, pk=pk)
        serializer = EmployeeSeralizer(employee)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # PUT /employees/<pk>/ → Full update
    # PATCH /employees/<pk>/ → Partial update
    def update(self, request, pk=None):
        employee = get_object_or_404(Employee, pk=pk)
        serializer = EmployeeSeralizer(employee, data=request.data, partial=False)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def partial_update(self, request, pk=None):
        employee = get_object_or_404(Employee, pk=pk)
        serializer = EmployeeSeralizer(employee, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE /employees/<pk>/ → Delete employee
    def destroy(self, request, pk=None):
        employee = get_object_or_404(Employee, pk=pk)
        employee.delete()
        return Response(
            {"message": "Employee deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )




# blogs view and the class view classes for the adding the blogs and the comments 

class BlogsView(generics.ListCreateAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer


class CommentsView(generics.ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSeralizer


class BlogDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    lookup_field = 'pk'



class CommentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSeralizer
    lookup_field = 'pk'