import uuid
from datetime import date
from decimal import Decimal, InvalidOperation
from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from .models import (
    Payment,
    Home,
    Room,
    Visitor,
    Facility,
    Complaint,
    Booking,
    ContactMessage,
)


def _safe_next_url(request, default_name):
    """Return a safe internal redirect target if provided via POST/GET."""
    next_url = (request.POST.get("next") or request.GET.get("next") or "").strip()
    if next_url.startswith("/") and not next_url.startswith("//"):
        return next_url
    return default_name


def home_page(request):
    home = Home.objects.first()
    return render(request, 'home.html', {'home': home})


# =========================================================
# ROOMS PAGE
# =========================================================

def room(request):
    room_list = Room.objects.exclude(room_name__iexact='room1').order_by('price')
    return render(request, 'rooms.html', {'rooms': room_list})


def facilities(request):
    facilities_qs = Facility.objects.filter(is_active=True)
    return render(request, 'facilities.html', {'facilities': facilities_qs})


def contact(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        subject = request.POST.get("subject", "general").strip()
        message = request.POST.get("message", "").strip()

        if not name or not email or not message:
            messages.error(request, "Please fill in your name, email, and message.")
            return redirect("contact")

        allowed_subjects = {c[0] for c in ContactMessage.SUBJECT_CHOICES}
        if subject not in allowed_subjects:
            subject = "general"

        ContactMessage.objects.create(
            name=name,
            email=email,
            phone=phone,
            subject=subject,
            message=message,
            is_replied=False
        )

        messages.success(
            request,
            "Your message has been sent successfully! Our warden desk will reply within 2 business hours."
        )
        return redirect("contact")

    return render(request, "contact.html")


def book_room(request):
    if request.method == "POST":
        user = request.user if request.user.is_authenticated else None
        fullname = (request.POST.get("fullname") or "").strip()
        email = (request.POST.get("email") or "").strip()
        phone = (request.POST.get("phone") or "").strip()
        studentid = (request.POST.get("studentid") or "").strip()
        roomtype = (request.POST.get("roomtype") or "2-Seater Sharing").strip()
        gender = (request.POST.get("gender") or "male").strip()
        movein = (request.POST.get("movein") or "").strip()
        duration = (request.POST.get("duration") or "6 months").strip()
        message = (request.POST.get("message") or "").strip()

        if user:
            if not fullname:
                fullname = user.first_name or user.username
            if not email:
                email = user.email or ""

        if not fullname or not phone or not movein:
            messages.error(request, "Please provide your name, phone number, and preferred move-in date.")
            return redirect(_safe_next_url(request, "book_room"))

        try:
            parsed_movein = date.fromisoformat(movein)
        except ValueError:
            messages.error(request, "Please enter a valid move-in date (YYYY-MM-DD).")
            return redirect(_safe_next_url(request, "book_room"))

        if gender not in {c[0] for c in Booking.GENDER_CHOICES}:
            gender = "male"

        Booking.objects.create(
            user=user,
            fullname=fullname,
            email=email,
            phone=phone,
            studentid=studentid or "Walk-in / Direct Inquiry",
            roomtype=roomtype,
            gender=gender,
            movein=parsed_movein,
            duration=duration,
            message=message,
            status="pending"
        )

        messages.success(
            request,
            f"Room booking request for {roomtype} submitted successfully! Our warden will contact you shortly."
        )
        return redirect(_safe_next_url(request, "book_room"))

    prefill = {}
    if request.user.is_authenticated:
        profile = getattr(request.user, "userprofile", None)
        prefill = {
            "fullname": request.user.first_name or request.user.username,
            "email": request.user.email,
            "phone": profile.phone if profile else "",
            "studentid": (profile.college or profile.student_id) if profile else "",
        }
    return render(request, "book_room.html", {"prefill": prefill})


def complaint(request):
    if request.method == "POST":
        user = request.user if request.user.is_authenticated else None
        name = (request.POST.get("name") or "").strip()
        room_no = (request.POST.get("room") or "").strip()
        phone = (request.POST.get("phone") or "").strip()
        email = (request.POST.get("email") or "").strip()
        category = (request.POST.get("category") or "maintenance").strip()
        priority = (request.POST.get("priority") or "medium").strip()
        subject = (request.POST.get("subject") or "").strip()
        message = (request.POST.get("message") or "").strip()

        if user:
            if not name:
                name = user.first_name or user.username
            if not email:
                email = user.email or ""

        if not name or not room_no or not subject or not message:
            messages.error(request, "Please complete all required ticket fields.")
            return redirect(_safe_next_url(request, "complaint"))

        if category not in {c[0] for c in Complaint.CATEGORY_CHOICES}:
            category = "maintenance"
        if priority not in {c[0] for c in Complaint.PRIORITY_CHOICES}:
            priority = "medium"

        Complaint.objects.create(
            user=user,
            name=name,
            room=room_no,
            phone=phone or "Registered",
            email=email,
            category=category,
            priority=priority,
            subject=subject,
            message=message,
            status="pending"
        )

        messages.success(
            request,
            f"Maintenance ticket '{subject}' submitted. Our technician will address it shortly."
        )
        return redirect(_safe_next_url(request, "complaint"))

    prefill = {}
    if request.user.is_authenticated:
        profile = getattr(request.user, "userprofile", None)
        prefill = {
            "name": request.user.first_name or request.user.username,
            "email": request.user.email,
            "phone": profile.phone if profile else "",
            "room": profile.room_number if profile else "",
        }
    return render(request, "complain.html", {"prefill": prefill})


def visitor(request):
    if request.method == "POST":
        user = request.user if request.user.is_authenticated else None
        visitor_name = (request.POST.get("visitor_name") or "").strip()
        phone = (request.POST.get("phone") or "").strip()
        student = (request.POST.get("student") or "").strip()
        room_no = (request.POST.get("room") or "").strip()
        relation = (request.POST.get("relation") or "parent").strip()
        visit_date = (request.POST.get("visit_date") or "").strip()
        purpose = (request.POST.get("purpose") or "").strip()

        if user and not student:
            student = user.first_name or user.username

        if not visitor_name or not phone or not student or not visit_date:
            messages.error(request, "Please fill in visitor name, phone, student name, and visit date.")
            return redirect(_safe_next_url(request, "visitor"))

        try:
            parsed_visit_date = date.fromisoformat(visit_date)
        except ValueError:
            messages.error(request, "Please enter a valid visit date (YYYY-MM-DD).")
            return redirect(_safe_next_url(request, "visitor"))

        if relation not in {c[0] for c in Visitor.RELATIONSHIP_CHOICES}:
            relation = "parent"

        Visitor.objects.create(
            user=user,
            visitor_name=visitor_name,
            phone=phone,
            student=student,
            room=room_no or "Reception Desk",
            relation=relation,
            visit_date=parsed_visit_date,
            purpose=purpose
        )

        messages.success(
            request,
            f"Visitor pass registered for {visitor_name} on {visit_date}."
        )
        return redirect(_safe_next_url(request, "visitor"))

    prefill = {}
    if request.user.is_authenticated:
        profile = getattr(request.user, "userprofile", None)
        prefill = {
            "student": request.user.first_name or request.user.username,
            "room": profile.room_number if profile else "",
        }
    return render(request, "visitor.html", {"prefill": prefill})


def payment(request):
    is_ajax = request.headers.get("X-Requested-With") == "XMLHttpRequest"

    if request.method == "POST":
        user = request.user if request.user.is_authenticated else None
        fullname = (request.POST.get("fullname") or "").strip()
        studentid = (request.POST.get("studentid") or "").strip()
        room_number = (request.POST.get("room_number") or "").strip()
        room_type = (request.POST.get("room_type") or "2-Seater Sharing").strip()
        amount_raw = (request.POST.get("amount") or "").replace(",", "").strip()
        payment_method = (request.POST.get("payment_method") or request.POST.get("payment") or "").strip()
        billing_month = (request.POST.get("billing_month") or "Current Academic Month").strip()

        if user:
            profile = getattr(user, "userprofile", None)
            if not fullname:
                fullname = user.first_name or user.username
            if not studentid:
                studentid = (profile.student_id or profile.college or user.username) if profile else user.username
            if not room_number:
                room_number = (profile.room_number or "Hostel Bed") if profile else "Hostel Bed"

        if not fullname or not amount_raw or not payment_method:
            err_msg = "Please provide resident name, valid amount, and payment method."
            if is_ajax:
                return JsonResponse({"ok": False, "error": err_msg}, status=400)
            messages.error(request, err_msg)
            return redirect("payment")

        if payment_method not in {c[0] for c in Payment.PAYMENT_METHODS}:
            err_msg = "Please select a valid payment method."
            if is_ajax:
                return JsonResponse({"ok": False, "error": err_msg}, status=400)
            messages.error(request, err_msg)
            return redirect("payment")

        try:
            amount_dec = Decimal(amount_raw)
            if amount_dec <= 0:
                raise InvalidOperation()
        except (InvalidOperation, ValueError):
            err_msg = "Please enter a valid positive amount in NPR."
            if is_ajax:
                return JsonResponse({"ok": False, "error": err_msg}, status=400)
            messages.error(request, err_msg)
            return redirect("payment")

        tx_id = f"HST-{uuid.uuid4().hex[:10].upper()}"

        pay_obj = Payment.objects.create(
            user=user,
            fullname=fullname,
            studentid=studentid or "Resident",
            room_number=room_number or "Assigned Bed",
            room_type=room_type,
            amount=amount_dec,
            payment_method=payment_method,
            payment_status="completed",
            transaction_id=tx_id,
            billing_month=billing_month,
        )

        if is_ajax:
            return JsonResponse({
                "ok": True,
                "transaction_id": pay_obj.transaction_id,
                "amount": f"{pay_obj.amount:,.0f}",
                "method": pay_obj.get_payment_method_display(),
                "billing_month": pay_obj.billing_month,
                "status": "COMPLETED",
            })

        messages.success(
            request,
            f"Payment of Rs. {pay_obj.amount:,.0f} recorded! Receipt ID: {pay_obj.transaction_id}"
        )
        return redirect(_safe_next_url(request, "payment"))

    # GET request context
    prefill = {
        "fullname": "",
        "studentid": "",
        "room_number": "",
        "room_type": "2-Seater Sharing",
        "amount": "10500",
    }
    if request.user.is_authenticated:
        profile = getattr(request.user, "userprofile", None)
        prefill["fullname"] = request.user.first_name or request.user.username
        if profile:
            prefill["studentid"] = profile.student_id or profile.college or request.user.username
            prefill["room_number"] = profile.room_number or "Room 204"
    return render(request, "payment.html", {"prefill": prefill})
