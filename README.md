🔹 Project Overview

The Employee Management System (EMS) is a full-stack web application designed to streamline and automate HR and administrative operations within an organization. It supports two main user roles: Administrator and Employee, enabling efficient management of employee data, salaries, departments, and internal communication.

In addition to core HR functionalities, the system integrates an AI-powered chatbot using Retrieval-Augmented Generation (RAG) and LLM (Ollama) to provide intelligent, real-time responses to employee queries such as policies, salary details, and notifications.

🧠 Key Features

👨‍💼 Admin Module

Secure admin authentication

Dashboard with employee & department insights

Department management (Add/Edit/Delete)

Employee management with filtering by department

Salary management:

Allowances & deductions handling

Automatic net salary calculation

Net Salary = Base + Allowances - Deductions

Payslip generation (PDF with print support)

Manage employee inquiries

Send and manage notifications

👩‍💻 Employee Module 

Secure registration & login

Profile viewing

Payslip viewing & download

Submit inquiries to admin

View notifications

Logout functionality

🤖 AI Chatbot (Advanced Feature)

Integrated inside employee dashboard

Hybrid system:

🔹 Database queries (salary, payslip, notifications)

🔹 RAG system (HR policies, FAQs, company rules)

🔹 LLM (Ollama) for natural language responses

Handles:

Leave policy

Attendance rules

Company policies

General employee queries

Provides intelligent, context-aware responses


🏗️ System Architecture

The project is divided into two Django apps:

🔹 adminapp

Handles all administrative operations and backend logic

🔹 employeeapp

Handles employee interactions and AI chatbot integration

🗄️ Database Design

Admin Side:

departmentdb – Department details

employeedb – Employee records

allowancedb – Salary allowances

deductiondb – Salary deductions

salarydb – Final salary data

notificationdb – Notifications

Employee Side:

Registerdb – User authentication

contactdb – Employee inquiries

⚙️ Technology Stack

Frontend: HTML, CSS, Bootstrap, JavaScript

Backend: Python, Django

Database: SQLite

AI Stack: FAISS, HuggingFace Embeddings, Ollama (LLM)

IDE: PyCharm

🎯 Key Highlights

Full-stack Django application

Role-based authentication system

Dynamic salary computation & PDF payslip generation

Modular and scalable architecture

AI-powered chatbot with RAG + LLM integration

Real-time data + intelligent query handling

📌 Conclusion

The Employee Management System is a robust and scalable platform that enhances HR workflows through automation and intelligent assistance. The integration of AI makes it more interactive, efficient, and future-ready.
