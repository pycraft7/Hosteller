from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.shortcuts import render, redirect
from .models import Payment
from .models import Home
from .models import Room
from .models import Visitor
from .models import Facility
from .models import Complaint
from .models import Booking
from .models import ContactMessage
from .models import signup



def home_page(request):
    home = Home.objects.first()

    context = {
        'home': home
    }

    return render(request, 'home.html', context)
    







# =========================================================
# ROOMS PAGE
# =========================================================

def room(request):

    # Get all rooms from database
    room_list = Room.objects.all().order_by('price')

    context = {
        'rooms': room_list
    }

    return render(request, 'rooms.html', context)





def facilities(request):

    # Get only active facilities
    facilities = Facility.objects.filter(
        is_active=True
    )

    context = {
        'facilities': facilities
    }

    return render(
        request,
        'facilities.html',
        context
    )



def contact(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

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
            "Your message has been sent successfully! We will get back to you soon."
        )

        return redirect("contact")

    return render(request, "contact.html")

def book_room(request):

    if request.method == "POST":

        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        studentid = request.POST.get("studentid")

        roomtype = request.POST.get("roomtype")
        gender = request.POST.get("gender")

        movein = request.POST.get("movein")
        duration = request.POST.get("duration")

        message = request.POST.get("message")

        Booking.objects.create(
            fullname=fullname,
            email=email,
            phone=phone,
            studentid=studentid,
            roomtype=roomtype,
            gender=gender,
            movein=movein,
            duration=duration,
            message=message,
            status="pending"
        )

        messages.success(
            request,
            "Your room booking request has been submitted successfully!"
        )

        return redirect("book_room")

    return render(request, "book_room.html")

def complaint(request):

    if request.method == "POST":

        name = request.POST.get("name")
        room = request.POST.get("room")
        phone = request.POST.get("phone")
        email = request.POST.get("email")
        category = request.POST.get("category")
        priority = request.POST.get("priority")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        # Save complaint
        Complaint.objects.create(
            name=name,
            room=room,
            phone=phone,
            email=email,
            category=category,
            priority=priority,
            subject=subject,
            message=message,
            status="pending"
        )

        messages.success(
            request,
            "Your complaint has been submitted successfully!"
        )

        return redirect("complaint")

    return render(
        request,
        "complain.html"
    )



def visitor(request):

    if request.method == "POST":

        visitor_name = request.POST.get("visitor_name")
        phone = request.POST.get("phone")
        student = request.POST.get("student")
        room = request.POST.get("room")
        relation = request.POST.get("relation")
        visit_date = request.POST.get("visit_date")
        purpose = request.POST.get("purpose")

        # Save visitor information
        Visitor.objects.create(
            visitor_name=visitor_name,
            phone=phone,
            student=student,
            room=room,
            relation=relation,
            visit_date=visit_date,
            purpose=purpose
        )

        messages.success(
            request,
            "Visitor information submitted successfully!"
        )

        return redirect("visitor")

    return render(request, "visitor.html")






def payment(request):

    if request.method == "POST":

        fullname = request.POST.get("fullname", "").strip()
        studentid = request.POST.get("studentid", "").strip()
        room_number = request.POST.get("room_number", "").strip()
        room_type = request.POST.get("room_type", "").strip()
        amount = request.POST.get("amount", "").strip()
        payment_method = request.POST.get("payment_method", "").strip()

        # Check required fields
        if not fullname:
            messages.error(request, "Please enter your full name.")
            return render(request, "payment.html")

        if not studentid:
            messages.error(request, "Please enter your student ID.")
            return render(request, "payment.html")

        if not room_number:
            messages.error(request, "Please enter your room number.")
            return render(request, "payment.html")

        if not room_type:
            messages.error(request, "Please select a room type.")
            return render(request, "payment.html")

        if not amount:
            messages.error(request, "Please enter the payment amount.")
            return render(request, "payment.html")

        if not payment_method:
            messages.error(request, "Please select a payment method.")
            return render(request, "payment.html")

        # Save payment
        Payment.objects.create(
            fullname=fullname,
            studentid=studentid,
            room_number=room_number,
            room_type=room_type,
            amount=amount,
            payment_method=payment_method,
            payment_status="pending"
        )

        messages.success(
            request,
            "Payment information submitted successfully!"
        )

        return redirect("payment")

    return render(request, "payment.html")

