
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import UserProfile


# =========================
# SIGNUP VIEW
# =========================



def signup(request):

    if request.method == "POST":

        fullname = request.POST.get("fullname", "").strip()
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip().lower()
        phone = request.POST.get("phone", "").strip()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")
        terms = request.POST.get("terms")

        if not all([fullname, username, email, phone, password, confirm_password]):
            messages.error(request, "All fields are required.")
            return redirect("signup")

        if not terms:
            messages.error(request, "Please accept Terms and Conditions.")
            return redirect("signup")

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect("signup")

        if len(password) < 8:
            messages.error(request, "Password must be at least 8 characters.")
            return redirect("signup")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("signup")

        if User.objects.filter(email__iexact=email).exists():
            messages.error(request, "Email already registered.")
            return redirect("signup")

        # Create User
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=fullname
        )

        # Create User Profile
        UserProfile.objects.create(
            user=user,
            phone=phone
        )

        messages.success(request, "Account created successfully!")

        return redirect("login")

    return render(request, "signup.html")

# =========================
# LOGIN VIEW
# =========================

def user_login(request):

    if request.method == "POST":

        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")

        if not email or not password:
            messages.error(request, "Please enter email and password.")
            return redirect("login")

        # Find user using email
        user = User.objects.filter(email__iexact=email).first()

        if user is not None:

            # Authenticate using username and password
            authenticated_user = authenticate(
                request,
                username=user.username,
                password=password
            )

            if authenticated_user is not None:

                login(request, authenticated_user)

                messages.success(request, "Login successful!")

                return redirect("dashboard")

        messages.error(request, "Invalid email or password.")
        return redirect("login")

    return render(request, "login.html")


# =========================
# LOGOUT VIEW
# =========================

def user_logout(request):

    logout(request)

    messages.success(request, "You have logged out successfully.")

    return redirect("login")




@login_required(login_url='login')
def dashboard(request):

    context = {
        'total_rooms': 0,
        'total_bookings': 0,
        'total_payments': 0,
    }

    return render(request, 'dashboard.html', context)