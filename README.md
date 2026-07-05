# django-auth-demo
# Django Custom Login System

A lightweight, local Django backend application featuring a custom authentication view flow. This project demonstrates how to build a login endpoint, bypass CSRF restrictions for developer testing, and validate HTTP POST requests using localized developer tools.

---

## 🛠️ Tools Used

* **Backend Framework:** Django 5.x (Python)
* **Development Environment:** Visual Studio Code (VS Code)
* **API Testing Client:** Thunder Client (VS Code Extension)
* **Version Control:** Git & GitHub

---

## 📐 Implementation Methods & Logic

### 1. Custom Authentication View
Instead of utilizing Django's built-in heavy authentication system, a custom function-based view (`login_view`) was created inside `views.py`. It explicitly captures user input and performs string matching against mock database credentials:
* **Target Username:** `sidra57`
* **Target Password:** `Sidra@57`

### 2. Handling Form Data (POST Requests)
The view extracts fields from the request body payload using Python's `request.POST.get()` method for safe parsing without throwing KeyError exceptions if fields are missing.

### 3. Testing via Local API Client (Thunder Client)
Because browser-based cloud applications (like the Postman web app) cannot look inward at a local machine's loopback address (`127.0.0.1`), **Thunder Client** was embedded directly into VS Code to run raw HTTP requests locally.

### 4. CSRF Exemption for Development Sandbox
To prevent Django's security middleware from blocking the API tester with a `403 Forbidden (CSRF cookie not set)` error, the view uses the `@csrf_exempt` decorator. This allows seamless local backend API validation without a frontend session cookie.

---

## 🚀 How to Set Up and Run Locally

### Step 1: Active your Virtual Environment
Open your terminal in the root directory of your project and run:
```bash
test\Scripts\activate
Step 2: Start the Django Server
Fire up your local development engine:

Bash
python manage.py runserver

🧪 How to Test the Login Endpoint
Open Thunder Client using the lightning bolt icon (⚡) on the left sidebar of VS Code.

Click New Request.

Set the request method type to POST.

Set the URL target to:

Plaintext
[http://127.0.0.1:8000/login/](http://127.0.0.1:8000/login/)
Click on the Body tab underneath the URL, and select the Form sub-option.

Enter the following key-value arguments into the fields:
Field Name (Key)	Input Value (Value)
username	sidra57
password	Sidra@57
Click the blue Send button.

Viewing Results
Successful Login: The terminal will show a log status of HTTP/1.1 200. In Thunder Client, click on the Response -> Preview tab to see your success page dynamically display: "Welcome sidra57".

Failed Login: Change the password to something invalid and press Send. The preview pane will update with the backend validation error text: "Invalid username or password
