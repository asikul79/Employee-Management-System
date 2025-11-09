
from django.shortcuts import render,redirect,get_object_or_404
from .models import Employee
from .forms import EmployeeForm
def home(request):
    return render(request,'Myapp/home.html')
def add_employee(request):
     if request.method=='POST':
          form=EmployeeForm(request.POST,request.FILES)
          if form.is_valid():
               form.save()
               return redirect ('display_employee')
     else:
          form=EmployeeForm()
     return render(request,'Myapp/add_employee.html',{'form':form})
def display_employee(request):
     employees=Employee.objects.all()
     return render(request,'Myapp/display_employee.html',{'employees':employees})
def update_employee(request, employee_id):
    employee = get_object_or_404(Employee, id=employee_id)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('display_employee')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'Myapp/update_employee.html', {'form': form})
def delete_employee(request,employee_id):
     employee=get_object_or_404(Employee,id=employee_id)
     if request.method =='POST':
          employee.delete()
          return redirect('display_employee')
     return render(request, 'Myapp/delete_employee.html',{'employee':employee})



