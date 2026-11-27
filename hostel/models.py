from django.db import models
from django.contrib.auth.models import User


# =========================================
# HOME
# =========================================

class Home(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    background_image = models.ImageField(
        upload_to='home/'
    )

    def __str__(self):
        return self.title


# =========================================
# ROOM
# =========================================

class Room(models.Model):

    ROOM_TYPES = [
        ('single', 'Single Room'),
        ('double', 'Double Room'),
        ('triple', 'Triple Room'),
        ('four', 'Four Sharing Room'),
        ('six', 'Six Sharing Room'),
        ('premium_double', 'Premium Double Room'),
    ]

    BATH_TYPES = [
        ('attached', 'Attached Bath'),
        ('common', 'Common Bath'),
    ]

    room_name = models.CharField(max_length=100)
    room_type = models.CharField(max_length=30, choices=ROOM_TYPES)
    image = models.ImageField(upload_to='rooms/', blank=True, null=True)
    description = models.TextField()
    beds = models.PositiveIntegerField()
    bathroom = models.CharField(max_length=20, choices=BATH_TYPES)
    wifi = models.BooleanField(default=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.room_name


# =========================================
# VISITOR
# =========================================

class Visitor(models.Model):

    RELATIONSHIP_CHOICES = [
        ('parent', 'Parent'),
        ('relative', 'Relative'),
        ('friend', 'Friend'),
        ('guardian', 'Guardian'),
        ('other', 'Other'),
    ]

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='visitors')
    visitor_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    student = models.CharField(max_length=100)
    room = models.CharField(max_length=30)
    relation = models.CharField(max_length=20, choices=RELATIONSHIP_CHOICES)
    visit_date = models.DateField()
    purpose = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.visitor_name} - {self.student}"


# =========================================
# PAYMENT
# =========================================

class Payment(models.Model):

    PAYMENT_METHODS = [
        ('esewa', 'eSewa'),
        ('khalti', 'Khalti'),
        ('fonepay', 'Fonepay QR'),
        ('bank', 'Bank Transfer'),
        ('cash', 'Cash'),
    ]

    PAYMENT_STATUS = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='payments')
    fullname = models.CharField(max_length=100)
    studentid = models.CharField(max_length=50)
    room_number = models.CharField(max_length=30)
    room_type = models.CharField(max_length=80)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS, default='pending')
    transaction_id = models.CharField(max_length=60, blank=True, default='')
    billing_month = models.CharField(max_length=40, blank=True, default='Current Month')
    payment_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.fullname} - Rs. {self.amount}"


# =========================================
# FACILITY
# =========================================

class Facility(models.Model):

    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='facilities/', blank=True, null=True)
    icon = models.CharField(max_length=100, default='fa-solid fa-building')
    feature = models.CharField(max_length=200, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.name


# =========================================
# ADDITIONAL SERVICE
# =========================================

class AdditionalService(models.Model):

    name = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=100, default='fa-solid fa-star')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.name


# =========================================
# COMPLAINT
# =========================================

class Complaint(models.Model):

    CATEGORY_CHOICES = [
        ('room', 'Room Related'),
        ('maintenance', 'Maintenance'),
        ('electricity', 'Electricity'),
        ('water', 'Water / Plumbing'),
        ('food', 'Food / Canteen'),
        ('cleaning', 'Cleaning'),
        ('security', 'Security'),
        ('other', 'Other'),
    ]

    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('rejected', 'Rejected'),
    ]

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='complaints')
    name = models.CharField(max_length=100)
    room = models.CharField(max_length=30)
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True, default='')

    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES)
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium')
    subject = models.CharField(max_length=200)
    message = models.TextField()

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"


# =========================================
# BOOKING
# =========================================

class Booking(models.Model):

    ROOM_TYPES = [
        ('single', 'Single Room'),
        ('double', 'Double Room'),
        ('triple', 'Triple Room'),
        ('dormitory', 'Dormitory'),
    ]

    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    ]

    DURATION_CHOICES = [
        ('1 month', '1 Month'),
        ('3 months', '3 Months'),
        ('6 months', '6 Months'),
        ('12 months', '12 Months'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='bookings')
    fullname = models.CharField(max_length=100)
    email = models.EmailField(blank=True, default='')
    phone = models.CharField(max_length=15)
    studentid = models.CharField(max_length=50, blank=True, default='Walk-in Visit')

    roomtype = models.CharField(max_length=80)
    gender = models.CharField(max_length=15, choices=GENDER_CHOICES, default='male')
    movein = models.DateField()
    duration = models.CharField(max_length=30, default='6 months')
    message = models.TextField(blank=True, null=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.fullname} - {self.roomtype}"


# =========================================
# NOTICE / WARDEN ANNOUNCEMENTS
# =========================================

class Notice(models.Model):

    CATEGORY_CHOICES = [
        ('general', 'General Notice'),
        ('meal', 'Dining & Meal'),
        ('maintenance', 'Maintenance'),
        ('rule', 'Discipline & Gate'),
    ]

    title = models.CharField(max_length=150)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='general')
    message = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


# =========================================
# CONTACT MESSAGE
# =========================================

class ContactMessage(models.Model):

    SUBJECT_CHOICES = [
        ('room', 'Room Booking'),
        ('payment', 'Payment'),
        ('facilities', 'Facilities'),
        ('complaint', 'Complaint'),
        ('general', 'General Inquiry'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15, blank=True, null=True)
    subject = models.CharField(max_length=50, choices=SUBJECT_CHOICES)
    message = models.TextField()
    is_replied = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"


class signup(models.Model):

    fullname = models.CharField(max_length=100)
    username = models.CharField(max_length=50, unique=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    password = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username
