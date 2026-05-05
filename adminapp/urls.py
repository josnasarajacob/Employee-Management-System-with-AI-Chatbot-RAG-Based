from django.urls import path
from adminapp import views


urlpatterns=[
    path('indexpage/', views.indexpage, name="indexpage"),
    path('employee_page/', views.employee_page, name="employee_page"),
    path('add_employee_page/', views.add_employee_page, name="add_employee_page"),
    path('save_employee/', views.save_employee, name="save_employee"),
    path('employee_profile_page/<int:pro_id>/', views.employee_profile_page, name="employee_profile_page"),
    path('edit_employee_page/<int:emp_id>/', views.edit_employee_page, name="edit_employee_page"),
    path('update_employee/<int:emp_id>/', views.update_employee, name="update_employee"),
    path('delete_employee/<int:del_id>/', views.delete_employee, name="delete_employee"),

    path('attendence_page/', views.attendence_page, name="attendence_page"),
    path('employee_leave_page/', views.employee_leave_page, name="employee_leave_page"),
    path('employee_department_page/', views.employee_department_page, name="employee_department_page"),
    path('filtered_department_page/<dept_name>/', views.filtered_department_page, name="filtered_department_page"),
    path('add_department_page/', views.add_department_page, name="add_department_page"),
    path('save_department/', views.save_department, name="save_department"),
    path('display_department/', views.display_department, name="display_department"),

    path('edit_department_page/<int:dept_id>/', views.edit_department_page, name="edit_department_page"),
    path('update_department/<int:dept_id>/', views.update_department, name="update_department"),
    path('delete_department/<int:del_id>/', views.delete_department, name="delete_department"),

    path('add_attendence_page/', views.add_attendence_page, name="add_attendence_page"),

    path('employee_salary_page/', views.employee_salary_page, name="employee_salary_page"),

    path('add_salary_page/<int:employee_id>/', views.add_salary_page, name="add_salary_page"),
    path('filtered_department_salary_page/<dept_name_salary>/', views.filtered_department_salary_page, name="filtered_department_salary_page"),

    path('add_allowance_page/<int:employee_id>/', views.add_allowance_page, name="add_allowance_page"),
    path('edit_allowance_page/<int:allowance_id>/', views.edit_allowance_page, name='edit_allowance_page'),
    path('delete_allowance/<int:allowance_id>/', views.delete_allowance, name='delete_allowance'),

    path('add_deduction_page/<int:employee_id>/', views.add_deduction_page, name="add_deduction_page"),
    path('edit_deduction_page/<int:deduction_id>/', views.edit_deduction_page, name='edit_deduction_page'),
    path('delete_deduction/<int:deduction_id>/', views.delete_deduction, name='delete_deduction'),


    path('employee_payslip_page/<int:employee_id>/', views.employee_payslip_page, name="employee_payslip_page"),

    path('employee_payslip_lists/', views.employee_payslip_lists, name="employee_payslip_lists"),
    path('display_enquiry/', views.display_enquiry, name="display_enquiry"),
    path('notificationpage/', views.notificationpage, name="notificationpage"),
    path('savenotification/', views.savenotification, name="savenotification"),
    path('admin_notifications/', views.admin_notifications, name="admin_notifications"),

    path('admin_login_page/', views.admin_login_page, name="admin_login_page"),
    path('admin_login_function/', views.admin_login_function, name="admin_login_function"),
    path('admin_logout/', views.admin_logout, name="admin_logout"),

]