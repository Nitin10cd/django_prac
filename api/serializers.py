# have to make a student serializer 
from  rest_framework import serializers
from students.models import Students
from employee.models import Employee

# student serializer
class StudentSeralizer(serializers.ModelSerializer):
    class Meta:
        model = Students
        fields = "__all__"

#employee serializer
class EmployeeSeralizer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = "__all__"

