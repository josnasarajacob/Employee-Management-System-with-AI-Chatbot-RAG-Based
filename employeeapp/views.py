from django.shortcuts import render, redirect, get_object_or_404
from employeeapp.models import registerdb,contactdb
from adminapp.models import employeedb,salarydb,allowancedb,deductiondb ,notificationdb ,departmentdb# Import from adminapp
from django.contrib import messages
from decimal import Decimal
from num2words import num2words

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.urls import reverse
import json

# from datetime import datetime
# from django.utils import timezone
# from django.contrib.auth import authenticate, login
# from django.contrib.auth.decorators import login_required
# Create your views here.

def user_login_or_register(request):
    if request.method == "POST":
        if 'login' in request.POST:
            # Login logic (existing code)
            username = request.POST.get('username')
            password = request.POST.get('userpassword')
            employee_id = request.POST.get('employee_id')

            if not username or not password or not employee_id:
                messages.warning(request, "All fields are required!")
                return redirect('user_login_or_register')

            # Check if employee exists in adminapp
            try:
                employee = employeedb.objects.get(employee_id=employee_id)
            except employeedb.DoesNotExist:
                messages.warning(request, "Invalid Employee ID!")
                return redirect('user_login_or_register')

            # Check the credentials from the registrationdb
            user = registerdb.objects.filter(username=username, userpassword=password).first()

            if user:
                # Successfully logged in
                request.session['username'] = username
                request.session['employee_id'] = employee_id
                messages.success(request, "Welcome to the Employee Dashboard!")
                return redirect('homepage')  # Adjust this to your employee homepage view
            else:
                messages.warning(request, "Invalid username or password!")
                return redirect('user_login_or_register')

        elif 'register' in request.POST:
            # Registration logic
            username = request.POST.get('username')
            useremail = request.POST.get('useremail')
            usermobile = request.POST.get('usermobile')
            userpassword = request.POST.get('userpassword')
            userconfirmpassword = request.POST.get('userconfirmpassword')

            # Check if all fields are provided
            if not username or not useremail or not usermobile or not userpassword or not userconfirmpassword:
                messages.warning(request, "All fields are required!")
                return redirect('user_login_or_register')

            # Check if passwords match
            if userpassword != userconfirmpassword:
                messages.warning(request, "Passwords do not match!")
                return redirect('user_login_or_register')

            # Create a new user and save it to the registrationdb
            new_user = registerdb(username=username, useremail=useremail, usermobile=usermobile,
                                   userpassword=userpassword)
            new_user.save()

            # Fetch the employee object using the user (Optional: You can link this to the employee's specific data later)
            try:
                # If the employee should be linked somehow, you can retrieve the employee here based on a business rule or logic
                # For example, you could link the user to the employee by name or role
                employee = employeedb.objects.first()  # Example: using the first employee
                new_user.employee_id = employee.employee_id  # Link employee_id
                new_user.save()
            except employeedb.DoesNotExist:
                messages.warning(request, "Employee ID not found!")
                return redirect('user_login_or_register')

            messages.success(request, "Registration successful. Please log in.")
            return redirect('user_login_or_register')  # Redirect to login page after successful registration

    return render(request, "userloginregistration.html")


def user_logout(request):
    # Delete session data for logged-in user
    if 'username' in request.session:
        del request.session['username']
    if 'employee_id' in request.session:
        del request.session['employee_id']  # Clear the employee ID from session

    # Show logout success message
    messages.success(request, "You have logged out successfully!")

    # Redirect to the login/registration page
    return redirect('user_login_or_register')

def homepage(request):
    department=departmentdb.objects.all()
    return render(request, "home.html",{'department':department})

def my_profile_page(request):
    # Get employee_id from session (assuming it is stored during login)
    employee_id = request.session.get('employee_id')

    if not employee_id:
        # If employee_id is not in session, redirect to login page
        messages.error(request, "You must be logged in to view your profile.")
        return redirect('user_login_or_register')

    try:
        # Fetch employee data from the employeedb model using employee_id
        employee = employeedb.objects.get(employee_id=employee_id)
    except employeedb.DoesNotExist:
        # If no employee is found with the provided employee_id, show an error message
        messages.error(request, "Employee not found.")
        return redirect('user_login_or_register')

    # Pass the employee data to the template
    return render(request, 'my_profile.html', {'employee': employee})

def my_payslip_page(request):
    # Get employee_id from session (set during login)
    employee_id = request.session.get('employee_id')

    if not employee_id:
        messages.error(request, "You must be logged in to view your payslip.")
        return redirect('user_login_or_register')

    # Fetch employee using the correct field
    employee = get_object_or_404(employeedb, employee_id=employee_id)

    # Fetch the latest salary record
    salary = salarydb.objects.filter(employee=employee).order_by('-id').first()

    if not salary:
        messages.error(request, "No salary record found for this employee.")
        return redirect('user_login_or_register')

    # Fetch allowances and deductions
    allowances = allowancedb.objects.filter(employee=employee)
    deductions = deductiondb.objects.filter(employee=employee)

    # Calculate totals and net salary safely
    total_allowances = sum(a.amount for a in allowances)
    total_deductions = sum(d.amount for d in deductions)
    basic_salary = salary.basic_salary if salary.basic_salary else Decimal('0.00')
    net_salary = basic_salary + total_allowances - total_deductions
    add_date = salary.add_date

    # Format salary month display
    salary_month_display = salary.salary_month.strftime('%B %Y') if salary.salary_month else "N/A"
    net_salary_in_words = num2words(net_salary, lang='en_IN') + " Rupees Only" if net_salary > 0 else "Zero Rupees Only"

    context = {
        'employee': employee,
        'salary': salary,
        'allowances': allowances,
        'deductions': deductions,
        'total_allowances': total_allowances,
        'total_deductions': total_deductions,
        'net_salary': net_salary,
        'net_salary_in_words': net_salary_in_words,
        'basic_salary':basic_salary,
        'salary_month_display': salary_month_display,
        'add_date': add_date

    }

    return render(request, 'my_payslip.html', context)

def contactpage(request):

    return render(request, "contact.html")


def savecontact(request):
    if request.method == "POST":
        cname = request.POST.get('contactname')
        cemail = request.POST.get('contactemail')
        cnumber = request.POST.get('contactnumber')
        csubject = request.POST.get('contactsubject')
        cmessage = request.POST.get('contactmessage')
        obj = contactdb(contactname=cname, contactemail=cemail, contactnumber=cnumber, contactsubject=csubject,
                        contactmessage=cmessage)
        obj.save()
        return redirect(contactpage)

def display_notification(request):
    data = notificationdb.objects.all().order_by('-id')  # Newest first
    return render(request, "notifications.html", {'data':data})


def chatbot(request):
    return render(request, "chatbot.html")

@csrf_exempt
def chat_response(request):
    if request.method == "POST":
        data = json.loads(request.body)
        user_query = data.get("message", "").strip().lower()

        responses = []

        # 👋 Greeting (MOVE THIS FIRST)
        if any(word in user_query for word in ["hi", "hello", "hey", "hii", "helo"]):
            return JsonResponse({
                "response": "Hello! How can I assist you today?"
            })

        # 🔍 VALID KEYWORDS
        valid_keywords = [
            "salary", "payslip", "notification",
            "leave", "policy", "attendance",
            "rules", "reimbursement", "company"
        ]

        is_valid_query = any(word in user_query for word in valid_keywords)

        # ❌ Block unrelated queries
        if not is_valid_query:
            return JsonResponse({
                "response": "Sorry, no relevant information found."
            })

        # ✅ Salary
        if "salary" in user_query:
            responses.append(get_salary(request))

        # ✅ Payslip
        if "payslip" in user_query:
            responses.append(get_payslip(request))

        # ✅ Notifications
        if "notification" in user_query:
            responses.append(get_notifications(request))

        # 📄 RAG
        if any(word in user_query for word in ["company","leave", "policy", "attendance", "rules", "reimbursement"]):
            try:
                from .rag_utils import query_rag

                rag_response = query_rag(user_query)

                if rag_response:
                    responses.append(rag_response)

            except Exception as e:
                print("RAG ERROR:", e)
                responses.append("Knowledge system is temporarily unavailable.")

        # 🔥 Final response
        final_response = "<br><br>".join(responses)

        return JsonResponse({
            "response": final_response
        })

    return JsonResponse({"error": "Invalid request"}, status=400)

def get_salary(request):
    employee_id = request.session.get('employee_id')

    if not employee_id:
        return "User not logged in."

    try:
        # Step 1: get employee object
        employee = employeedb.objects.get(employee_id=employee_id)

        # Step 2: get salary using ForeignKey
        salary = salarydb.objects.filter(employee=employee).order_by('-id').first()

        # salary = salarydb.objects.filter(employee=employee).order_by('-date').first()
        if salary:
            return f"{employee.employee_name}, Your net salary for {salary.salary_month.strftime('%B %Y')} is ₹{salary.net_salary} "
        else:
            return "Salary data not found."

    except employeedb.DoesNotExist:
        return "Employee record not found."

#
def get_payslip(request):
    payslip_url = reverse('my_payslip_page')

    return f'Your payslip is ready. <a href="{payslip_url}" target="_blank">Click here to view/download</a>'

#
def get_notifications(request):
    notifications = notificationdb.objects.all().order_by('-id')

    if notifications.exists():
        result = "All notifications:<br>"

        for n in notifications:
            result += f"📅 {n.notificationname}<br>"
            result += f"📌 {n.notificationsubject}<br>"
            result += f"💬 {n.notificationmessage}<br>"
            result += "-----------------------------------------------------<br>"

        return result
    else:
        return "No notifications available."