from datetime import timedelta
from django.utils import timezone
from django.db.models import Q, Sum
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .models import UserProfile
from hostel.models import Room, Booking, Payment, Complaint, Visitor, Notice


def _get_live_meal_status():
    """Return current or upcoming hostel meal routine in Kathmandu local time."""
    ktm_now = timezone.localtime(timezone.now())
    hour_min = ktm_now.hour * 60 + ktm_now.minute

    schedule = [
        (7 * 60, 8 * 60 + 30, "Breakfast", "07:00 – 08:30 AM", "Tea, egg/chana, roti or toast"),
        (9 * 60 + 30, 11 * 60, "Lunch", "09:30 – 11:00 AM", "Dal, rice, seasonal sabji & achar"),
        (16 * 60, 17 * 60 + 30, "Tea & Khaja", "04:00 – 05:30 PM", "Tea with chowmein, samosa or pakoda"),
        (19 * 60 + 30, 21 * 60, "Dinner", "07:30 – 09:00 PM", "Roti/rice, dal, sabji (Chicken/Paneer Wed & Sat)"),
    ]

    for start, end, title, window, menu in schedule:
        if start <= hour_min <= end:
            return {"badge": "Now", "title": title, "window": window, "menu": menu, "is_live": True}
    for start, end, title, window, menu in schedule:
        if hour_min < start:
            return {"badge": "Next", "title": title, "window": window, "menu": menu, "is_live": False}

    # After 9:00 PM -> tomorrow breakfast
    _, _, title, window, menu = schedule[0]
    return {"badge": "Tomorrow", "title": title, "window": window, "menu": menu, "is_live": False}


def _safe_next_url(request, default_name):
    """Return a safe internal redirect target if provided via POST/GET."""
    next_url = (request.POST.get("next") or request.GET.get("next") or "").strip()
    if next_url.startswith("/") and not next_url.startswith("//"):
        return next_url
    return default_name


# =========================
# SIGNUP VIEW
# =========================

def signup(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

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

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=fullname
        )

        UserProfile.objects.create(
            user=user,
            phone=phone
        )

        messages.success(request, "Account created successfully! Please sign in.")
        return redirect("login")

    return render(request, "signup.html")


# =========================
# LOGIN VIEW
# =========================

def user_login(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        remember = request.POST.get("remember")

        if not email or not password:
            messages.error(request, "Please enter email and password.")
            return redirect("login")

        user = User.objects.filter(email__iexact=email).first()
        if user is not None:
            authenticated_user = authenticate(
                request,
                username=user.username,
                password=password
            )
            if authenticated_user is not None:
                login(request, authenticated_user)
                if not remember:
                    request.session.set_expiry(0)
                messages.success(request, f"Welcome back, {authenticated_user.first_name or authenticated_user.username}.")
                return redirect(_safe_next_url(request, "dashboard"))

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


# =========================
# RESIDENT DASHBOARD
# =========================

@login_required(login_url='login')
def dashboard(request):
    user = request.user
    profile, _ = UserProfile.objects.get_or_create(user=user)
    user_email = (user.email or "").strip()

    # Scope resident records by user FK or matching email
    booking_q = Q(user=user)
    complaint_q = Q(user=user)
    if user_email:
        booking_q |= Q(email__iexact=user_email)
        complaint_q |= Q(email__iexact=user_email)

    my_bookings = Booking.objects.filter(booking_q).order_by('-created_at')
    my_payments = Payment.objects.filter(user=user).order_by('-payment_date')
    my_complaints = Complaint.objects.filter(complaint_q).order_by('-created_at')
    my_visitors = Visitor.objects.filter(user=user).order_by('-visit_date', '-created_at')

    available_rooms = Room.objects.filter(available=True).exclude(room_name__iexact='room1').order_by('price')
    notices = Notice.objects.filter(is_active=True)[:4]

    total_paid_agg = my_payments.filter(payment_status='completed').aggregate(total=Sum('amount'))
    total_paid = total_paid_agg['total'] or 0

    open_tickets_count = my_complaints.filter(status__in=['pending', 'in_progress']).count()
    resolved_tickets_count = my_complaints.filter(status='resolved').count()

    active_booking = my_bookings.filter(status='approved').first() or my_bookings.first()
    assigned_room = profile.room_number or (active_booking.roomtype if active_booking else "Not Assigned")

    # Determine monthly fee rate from room or booking
    monthly_fee = "10,500"
    if "single" in assigned_room.lower():
        monthly_fee = "14,500"
    elif "dorm" in assigned_room.lower() or "4-seater" in assigned_room.lower():
        monthly_fee = "8,000"
    elif "3-seater" in assigned_room.lower():
        monthly_fee = "9,200"

    ktm_now = timezone.localtime(timezone.now())

    context = {
        'profile': profile,
        'total_rooms': available_rooms.count(),
        'available_rooms': available_rooms[:4],
        'total_bookings': my_bookings.count(),
        'my_bookings': my_bookings,
        'active_booking': active_booking,
        'assigned_room': assigned_room,
        'monthly_fee': monthly_fee,
        'total_payments': f"{total_paid:,.0f}",
        'my_payments': my_payments,
        'my_complaints': my_complaints,
        'open_tickets_count': open_tickets_count,
        'resolved_tickets_count': resolved_tickets_count,
        'my_visitors': my_visitors,
        'total_visitors': my_visitors.count(),
        'notices': notices,
        'live_meal': _get_live_meal_status(),
        'ktm_date': ktm_now.strftime("%A, %d %b %Y"),
    }
    return render(request, 'dashboard.html', context)


@login_required(login_url='login')
@require_POST
def update_profile(request):
    user = request.user
    profile, _ = UserProfile.objects.get_or_create(user=user)

    fullname = request.POST.get("fullname", "").strip()
    phone = request.POST.get("phone", "").strip()
    college = request.POST.get("college", "").strip()
    student_id = request.POST.get("student_id", "").strip()
    wing = request.POST.get("wing", "boys").strip()
    room_number = request.POST.get("room_number", "").strip()
    guardian_name = request.POST.get("guardian_name", "").strip()
    guardian_phone = request.POST.get("guardian_phone", "").strip()
    home_address = request.POST.get("home_address", "").strip()

    if fullname:
        user.first_name = fullname
        user.save(update_fields=['first_name'])

    profile.phone = phone
    profile.college = college
    profile.student_id = student_id
    if wing in ('boys', 'girls', 'other'):
        profile.wing = wing
    profile.room_number = room_number
    profile.guardian_name = guardian_name
    profile.guardian_phone = guardian_phone
    profile.home_address = home_address
    profile.save()

    messages.success(request, "Resident profile & guardian details updated successfully.")
    return redirect("/accounts/dashboard/#profile")


@login_required(login_url='login')
@require_POST
def cancel_booking(request, booking_id):
    user = request.user
    user_email = (user.email or "").strip()
    booking_q = Q(id=booking_id) & (Q(user=user) | (Q(email__iexact=user_email) if user_email else Q(pk__isnull=True)))
    booking = get_object_or_404(Booking, booking_q)
    if booking.status == 'pending':
        booking.status = 'cancelled'
        booking.save(update_fields=['status'])
        messages.success(request, f"Booking request for {booking.roomtype} has been cancelled.")
    else:
        messages.error(request, "Only pending booking requests can be cancelled online.")
    return redirect("/accounts/dashboard/#bookings")
