from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from adminapp.models import departmentdb,employeedb,allowancedb,deductiondb,salarydb,notificationdb
from employeeapp.models import contactdb

from django.utils.datastructures import MultiValueDictKeyError
from django.core.files.storage import FileSystemStorage
from datetime import datetime
from datetime import date
from num2words import num2words
from decimal import Decimal
from django.contrib import messages
from django.utils.timezone import now

# Create your views here.
def indexpage(request):
    departments=departmentdb.objects.count()
    dept = departmentdb.objects.all()
    employees=employeedb.objects.count()

    return render(request, "index.html",{'departments':departments,'employees':employees,'dept':dept})

def employee_page(request):
    dept=departmentdb.objects.all()
    emp=employeedb.objects.all()
    return render(request, "employee.html",{'dept':dept,'emp':emp})
def add_employee_page(request):
    department = departmentdb.objects.all()
    dept = departmentdb.objects.all()

    return render(request, "add_employee.html",{'department':department,'dept':dept})
def save_employee(request):
    if request.method == "POST":
        # Basic Information
        fullname = request.POST.get('emp_name')
        birthdate_raw = request.POST.get('emp_birth_date')
        birthdate = None

        if birthdate_raw:
            try:
                # Directly parse the date in YYYY-MM-DD format
                birthdate = datetime.strptime(birthdate_raw, '%Y-%m-%d').date()
            except ValueError:
                pass  # Handle invalid date format, maybe log or set a default date invalid date formats if needed



        gender = request.POST.get('emp_gender')
        image = request.FILES.get('emp_image')

        # Employee Details
        employeeid = request.POST.get('emp_id')
        designation = request.POST.get('emp_designation')
        department = request.POST.get('emp_department')
        employeetype = request.POST.get('emp_type')
        worklocation = request.POST.get('emp_work_location')
        basesalary = request.POST.get('emp_base_salary')

        # Contact Information
        email = request.POST.get('emp_email')
        mobile = request.POST.get('emp_mobile_number')
        address = request.POST.get('emp_address')
        pincode = request.POST.get('emp_pincode')
        state = request.POST.get('emp_state')
        country = request.POST.get('emp_country')
        emergencycontact = request.POST.get('emp_emergency_contact')
        contactrelation = request.POST.get('emp_contact_relation')

        # Create and save the EmployeeDetails object
        obj = employeedb(
            employee_name=fullname,
            employee_birth_date=birthdate,
            employee_gender=gender,
            employee_image=image,
            employee_id=employeeid,
            employee_designation=designation,
            employee_department=department,
            employee_type=employeetype,
            employee_work_location=worklocation,
            employee_base_salary=basesalary,
            employee_email=email,
            employee_mobile=mobile,
            employee_address=address,
            employee_pincode=pincode,
            employee_state=state,
            employee_country=country,
            employee_emergency_contact=emergencycontact,
            employee_emergency_contact_relation=contactrelation,
        )
        obj.save()
        return redirect('add_employee_page')  # Replace with your actual redirection path
def edit_employee_page(request, emp_id):
    emp = employeedb.objects.get(id=emp_id)
    dep=departmentdb.objects.all()
    dept = departmentdb.objects.all()

    return render(request, "edit_employee.html", {'emp': emp,'dep':dep,'dept':dept})
def update_employee(request, emp_id):
    if request.method == "POST":
        # Fetch form data
        fullname = request.POST.get('emp_name')
        birthdate_raw = request.POST.get('emp_birth_date')  # Get the birth date
        gender = request.POST.get('emp_gender')
        employeeid = request.POST.get('emp_id')
        designation = request.POST.get('emp_designation')
        department = request.POST.get('emp_department')
        employeetype = request.POST.get('emp_type')
        worklocation = request.POST.get('emp_work_location')
        basesalary = request.POST.get('emp_base_salary')
        email = request.POST.get('emp_email')
        mobile = request.POST.get('emp_mobile_number')
        address = request.POST.get('emp_address')
        pincode = request.POST.get('emp_pincode')
        state = request.POST.get('emp_state')
        country = request.POST.get('emp_country')
        emergencycontact = request.POST.get('emp_emergency_contact')
        contactrelation = request.POST.get('emp_contact_relation')

        # Handle birthdate
        try:
            birthdate = datetime.strptime(birthdate_raw, '%Y-%m-%d').date()
        except ValueError:
            birthdate = employeedb.objects.get(id=emp_id).employee_birth_date  # Keep the existing date

        # Handle image upload
        try:
            image = request.FILES['emp_image']
            fs = FileSystemStorage()
            file = fs.save(image.name, image)
        except MultiValueDictKeyError:
            file = employeedb.objects.get(id=emp_id).employee_image

        # Update the employee record
        employeedb.objects.filter(id=emp_id).update(
            employee_name=fullname,
            employee_birth_date=birthdate,
            employee_gender=gender,
            employee_image=file,
            employee_id=employeeid,
            employee_designation=designation,
            employee_department=department,
            employee_type=employeetype,
            employee_work_location=worklocation,
            employee_base_salary=basesalary,
            employee_email=email,
            employee_mobile=mobile,
            employee_address=address,
            employee_pincode=pincode,
            employee_state=state,
            employee_country=country,
            employee_emergency_contact=emergencycontact,
            employee_emergency_contact_relation=contactrelation
        )

        # Redirect to employee list or detail page
        return redirect('employee_page')
def delete_employee(request, del_id):
    x = employeedb.objects.filter(id=del_id)
    x.delete()
    return redirect('employee_page')
def employee_profile_page(request,pro_id):
    employee = employeedb.objects.get(id=pro_id)
    dept = departmentdb.objects.all()

    return render(request, "employee_profile.html",{'employee':employee,'dept':dept})

def attendence_page(request):
    return render(request, "attendence.html")
def add_attendence_page(request):
    return render(request, "add_attendence.html")

def employee_leave_page(request):
    return render(request, "employee_leave.html")

def employee_department_page(request):
    dept=departmentdb.objects.all()
    return render(request, "employee_department.html",{'dept':dept})
def add_department_page(request):
    dept = departmentdb.objects.all()

    return render(request, "add_department.html",{'dept':dept})
def save_department(request):
    if request.method=="POST":
        name=request.POST.get('d_name')
        description=request.POST.get('d_description')

        image = request.FILES['d_image']
        obj=departmentdb(department_name=name,department_description=description,department_image=image)
        obj.save()
        return redirect(add_department_page)

def display_department(request):
    all_dept = departmentdb.objects.all()
    dept = departmentdb.objects.all()

    return render(request,"display_department.html",{'all_dept':all_dept,'dept':dept})
def edit_department_page(request, dept_id):
    dept = departmentdb.objects.get(id=dept_id)
    x=departmentdb.objects.all()
    return render(request, "edit_department.html", {'dept': dept,'x':x})
def update_department(request,dept_id):
    if request.method=="POST":
        name=request.POST.get('department_name')
        description=request.POST.get('department_description')

        try:
            image = request.FILES['department_image']
            fs = FileSystemStorage()
            file = fs.save(image.name, image)
        except MultiValueDictKeyError:
            file = departmentdb.objects.get(id=dept_id).d_image
        departmentdb.objects.filter(id=dept_id).update(department_name=name,department_description=description,department_image=image)
        return redirect(employee_department_page)
def delete_department(request,del_id):
    x=departmentdb.objects.filter(id=del_id)
    x.delete()
    return redirect(employee_department_page)

def filtered_department_page(request,dept_name): #employees filtered by departments
    employees=employeedb.objects.filter(employee_department=dept_name)
    dept = departmentdb.objects.all()

    return render(request, "filtered_department.html",{'employees':employees,'dept':dept})

def employee_salary_page(request):
    dept = departmentdb.objects.all()
    employee = employeedb.objects.all()
    return render(request, "employee_salary.html",{'employee':employee,'dept':dept})
def filtered_department_salary_page(request,dept_name_salary):
    employees_sal=employeedb.objects.filter(employee_department=dept_name_salary)
    dept = departmentdb.objects.all()
    return render(request, "filtered_department_salary.html",{'employees_sal':employees_sal,'dept':dept})
def add_salary_page(request, employee_id):
    dept = departmentdb.objects.all()

    employee = get_object_or_404(employeedb, id=employee_id)

    # Get current month and year
    current_month = now().month
    current_year = now().year

    # Fetch allowances and deductions
    allowances = allowancedb.objects.filter(employee=employee)
    deductions = deductiondb.objects.filter(employee=employee)

    # Calculate total allowances and deductions dynamically
    total_allowances = sum(a.amount for a in allowances)
    total_deductions = sum(d.amount for d in deductions)

    # Get employee's base salary from employeedb
    base_salary = employee.employee_base_salary if employee.employee_base_salary else Decimal('0.00')

    # Calculate net salary
    net_salary = base_salary + total_allowances - total_deductions

    if request.method == "POST":
        add_date = request.POST.get('add_date')
        salary_month_str = request.POST.get("salary_month")
        if salary_month_str:
            try:
                salary_month = date.fromisoformat(salary_month_str + "-01")  # YYYY-MM
            except ValueError:
                salary_month = date(current_year, current_month, 1)  # Default if invalid
        else:
            salary_month = date(current_year, current_month, 1)  # Default if missing

        # Always create a new salary entry (no overwriting)
        salary = salarydb.objects.create(
            employee=employee,
            add_date=add_date,
            salary_month=salary_month,
            basic_salary=base_salary,
            total_allowances=total_allowances,
            total_deductions=total_deductions,
            net_salary=net_salary,
        )

        messages.success(request, f"Salary for {salary_month.strftime('%B %Y')} added successfully!")

        return redirect("employee_payslip_page", employee_id=employee.id)

    context = {
        "employee": employee,
        "allowances": allowances,
        "deductions": deductions,
        "total_allowances": total_allowances,
        "total_deductions": total_deductions,
        "net_salary": net_salary,

        "current_month": current_month,
        "current_year": current_year,
        "dept":dept
    }
    return render(request, "add_salary.html", context)
def add_allowance_page(request, employee_id):
    dept = departmentdb.objects.all()

    employee = employeedb.objects.get(id=employee_id)

    if request.method == 'POST':
        allowance_name = request.POST['allowance_name']
        amount = request.POST['amount']

        # Create and save allowance
        allowance = allowancedb(employee=employee, allowance_name=allowance_name, amount=amount)
        allowance.save()

        return redirect('add_salary_page', employee_id=employee.id)

    return render(request, 'add_allowance.html', {'employee': employee,'dept':dept})
def edit_allowance_page(request, allowance_id):
    dept = departmentdb.objects.all()

    allowance = get_object_or_404(allowancedb, id=allowance_id)
    employee = allowance.employee

    if request.method == 'POST':
        allowance.allowance_name = request.POST['allowance_name']
        allowance.amount = request.POST['amount']
        allowance.save()

        return redirect('add_salary_page', employee_id=employee.id)

    return render(request, 'edit_allowance.html', {'allowance': allowance, 'employee': employee,'dept':dept})
def delete_allowance(request, allowance_id):
    allowance = get_object_or_404(allowancedb, id=allowance_id)
    employee_id = allowance.employee.id

    if request.method == 'POST':
        allowance.delete()
        return redirect('add_salary_page', employee_id=employee_id)

    return render(request, 'delete_confirmation.html', {'object': allowance, 'type': 'allowance'})
def add_deduction_page(request, employee_id):
    dept = departmentdb.objects.all()

    employee = employeedb.objects.get(id=employee_id)

    if request.method == 'POST':
        deduction_name = request.POST['deduction_name']
        amount = request.POST['amount']

        # Create and save deduction
        deduction = deductiondb(employee=employee, deduction_name=deduction_name, amount=amount)
        deduction.save()

        return redirect('add_salary_page', employee_id=employee.id)

    return render(request, 'add_deduction.html', {'employee': employee,'dept':dept})
def edit_deduction_page(request, deduction_id):
    dept = departmentdb.objects.all()

    deduction = get_object_or_404(deductiondb, id=deduction_id)
    employee = deduction.employee

    if request.method == 'POST':
        deduction.deduction_name = request.POST['deduction_name']
        deduction.amount = request.POST['amount']
        deduction.save()

        return redirect('add_salary_page', employee_id=employee.id)

    return render(request, 'edit_deduction.html', {'deduction': deduction, 'employee': employee,'dept':dept})
def delete_deduction(request, deduction_id):
    deduction = get_object_or_404(deductiondb, id=deduction_id)
    employee_id = deduction.employee.id

    if request.method == 'POST':
        deduction.delete()
        return redirect('add_salary_page', employee_id=employee_id)

    return render(request, 'delete_confirmation.html', {'object': deduction, 'type': 'deduction'})
def employee_payslip_page(request, employee_id):
    dept = departmentdb.objects.all()

    employee = get_object_or_404(employeedb, id=employee_id)

    # Fetch latest salary entry based on ID (not salary_month)
    salary = salarydb.objects.filter(employee=employee).order_by('-id').first()
    allowances = allowancedb.objects.filter(employee=employee)
    deductions = deductiondb.objects.filter(employee=employee)
    # Ensure salary exists before accessing its attributes
    if salary:
        salary_month_display = salary.salary_month.strftime('%B %Y') if salary.salary_month else "N/A"
        add_date=salary.add_date
        basic_salary = salary.basic_salary
        total_allowances = salary.total_allowances
        total_deductions = salary.total_deductions
        net_salary = salary.net_salary
    else:
        salary_month_display = "N/A"
        basic_salary = total_allowances = total_deductions = net_salary = 0  # Default values

    # Convert net salary to words
    net_salary_in_words = num2words(net_salary, lang='en_IN') + " Rupees Only" if net_salary > 0 else "Zero Rupees Only"

    context = {
        'employee': employee,
        'salary': salary,
        'allowances': allowances,
        'deductions': deductions,
        'basic_salary': basic_salary,
        'total_allowances': total_allowances,
        'total_deductions': total_deductions,
        'net_salary': net_salary,
        'net_salary_in_words': net_salary_in_words,
        'salary_month_display': salary_month_display,
        'add_date':add_date,
        'dept':dept
    }

    return render(request, 'employee_payslip.html', context)

def employee_payslip_lists(request):
    dept = departmentdb.objects.all()

    salary = salarydb.objects.all().order_by('-id')  # Orders by id in descending order to get all records in reverse order
    return render(request, "employee_payslip_lists.html", {'salary': salary,'dept':dept})

def display_enquiry(request):
    dept = departmentdb.objects.all()

    data=contactdb.objects.all().order_by('-id')
    return render(request, "employee_enquiry.html", {'data':data,'dept':dept})

def notificationpage(request):
    return render(request, "add_notification.html")
def savenotification(request):
    if request.method == "POST":
        nname = request.POST.get('notificationname')
        nemail = request.POST.get('notificationemail')
        nnumber = request.POST.get('notificationnumber')
        nsubject = request.POST.get('notificationsubject')
        nmessage = request.POST.get('notificationmessage')
        obj = notificationdb(notificationname=nname, notificationemail=nemail, notificationnumber=nnumber, notificationsubject=nsubject,
                        notificationmessage=nmessage)
        obj.save()
        return redirect(notificationpage)

def admin_notifications(request):
    dept = departmentdb.objects.all()

    data = notificationdb.objects.all().order_by('-id')  # Newest first
    return render(request, "display_notifications.html", {'data':data,'dept':dept})
def admin_login_page(request):
    return render(request, "admin_login.html")
def admin_login_function(request):
    if request.method=="POST":
        un=request.POST.get('username')
        pwd=request.POST.get('password')
        if User.objects.filter(username__contains=un).exists():
            x=authenticate(username=un,password=pwd)
            if x is not None:
                login(request,x)
                request.session['username']=un
                request.session['password']=pwd
                return redirect(indexpage)
            else:
                return redirect(admin_login_page)
        else:
            return redirect(admin_login_page)

def admin_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect(admin_login_page)