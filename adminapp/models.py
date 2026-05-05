from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class departmentdb(models.Model):
    department_name=models.CharField(max_length=100,null=True,blank=True)
    department_description = models.CharField(max_length=100, null=True, blank=True)
    department_image = models.ImageField(upload_to="department images", null=True, blank=True)

class employeedb(models.Model):
    # Basic Information
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    employee_name = models.CharField(max_length=200, null=True, blank=True)
    employee_birth_date = models.DateField(null=True, blank=True)
    employee_gender = models.CharField(max_length=10, choices=[("Male", "Male"), ("Female", "Female")], null=True, blank=True)
    employee_image = models.ImageField(upload_to="employee images", null=True, blank=True)

    # Employee Details
    employee_id = models.PositiveIntegerField(unique=True, null=True, blank=True)
    employee_designation = models.CharField(max_length=100, null=True, blank=True)
    employee_department = models.CharField(max_length=100, null=True, blank=True)
    employee_type = models.CharField(max_length=50, null=True, blank=True)
    employee_work_location = models.CharField(max_length=200, null=True, blank=True)
    employee_base_salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    # Contact Information
    employee_email = models.CharField(max_length=255, unique=True, null=True, blank=True)
    employee_mobile = models.IntegerField(null=True, blank=True)
    employee_address = models.CharField(max_length=100,null=True, blank=True)
    employee_pincode = models.IntegerField(null=True, blank=True)
    employee_state = models.CharField(max_length=100, null=True, blank=True)
    employee_country = models.CharField(max_length=100, null=True, blank=True)
    employee_emergency_contact = models.IntegerField(null=True, blank=True)
    employee_emergency_contact_relation = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return f"{self.employee_name} ({self.employee_id})"

class allowancedb(models.Model):
    employee = models.ForeignKey(employeedb, on_delete=models.CASCADE)
    allowance_name = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)

class deductiondb(models.Model):
    employee = models.ForeignKey(employeedb, on_delete=models.CASCADE)
    deduction_name = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)

class salarydb(models.Model):
    employee = models.ForeignKey(employeedb, on_delete=models.CASCADE)  # Change OneToOneField to ForeignKey
    basic_salary = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_allowances = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_deductions = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    net_salary = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    add_date=models.CharField(max_length=100,null=True,blank=True)
    salary_month = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.employee.employee_id} - {self.salary_month}"

class notificationdb(models.Model):
    notificationname=models.CharField(max_length=100,null=True,blank=True)
    notificationemail = models.CharField(max_length=100, null=True, blank=True)
    notificationnumber=models.IntegerField(null=True,blank=True)
    notificationsubject = models.CharField(max_length=100, null=True, blank=True)
    notificationmessage=models.CharField(max_length=100,null=True,blank=True)