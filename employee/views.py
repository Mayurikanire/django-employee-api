from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Employee
# Create your views here.

@api_view(['GET','POST','PUT','DELETE'])
def employee_view(request):
    if request.method == 'GET':
        employees = Employee.objects.all()
        
        data = []
        for emp in employees:
            data.append({
                'id': emp.id,
                'name': emp.name,
                'email': emp.email,
                'department': emp.department,
                'salary': emp.salary,
            })
        return Response(data)
    elif request.method == 'POST':
        name = request.data.get('name')
        email = request.data.get('email')
        department = request.data.get('department')
        salary = request.data.get('salary')
        
        emp = Employee.objects.create(
            name = name,
            email = email,
            department = department,
            salary = salary,
        )
            
        
        return Response({
            "message": "Employee created",
            "id": emp.id 
        })
    
    elif request.method == 'PUT':
        emp_id = request.data.get('id')
        
        try:
            emp = Employee.objects.get(id=emp_id)
        except:
            return Response({"error": "Employee not found"})
        
        #update fields
        emp.name = request.data.get('name',emp.name)
        emp.email = request.data.get('email',emp.email)
        emp.department = request.data.get('department',emp.department)
        emp.salary = request.data.get('salary',emp.salary)
        
        emp.save()
        
        return Response({"message": "Employee updated"})
        
    elif request.method == 'DELETE':
        emp_id = request.data.get('id')
        
        try:
            emp = Employee.objects.get(id=emp_id)
        except:
            return Response({"error": "Employee not found"})
        
        emp.delete()
        
        return Response({"message": "Employee deleted"})


print("Testing feature branch")  
print("New branch created")                  