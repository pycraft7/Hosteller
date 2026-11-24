from django.db import models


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

    room_name = models.CharField(
        max_length=100
    )

    room_type = models.CharField(
        max_length=30,
        choices=ROOM_TYPES
    )

    image = models.ImageField(
        upload_to='rooms/',
        blank=True,
        null=True
    )

    description = models.TextField()

    beds = models.PositiveIntegerField()

    bathroom = models.CharField(
        max_length=20,
        choices=BATH_TYPES
    )

    wifi = models.BooleanField(
        default=True
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    available = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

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

    visitor_name = models.CharField(
        max_length=100
    )

    phone = models.CharField(
        max_length=15
    )

    student = models.CharField(
        max_length=100
    )

    room = models.CharField(
        max_length=20
    )

    relation = models.CharField(
        max_length=20,
        choices=RELATIONSHIP_CHOICES
    )

    visit_date = models.DateField()

    purpose = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.visitor_name} - {self.student}"


# =========================================
# PAYMENT
# =========================================

class Payment(models.Model):

    PAYMENT_METHODS = [
        ('esewa', 'eSewa'),
        ('khalti', 'Khalti'),
        ('bank', 'Bank Transfer'),
        ('cash', 'Cash'),
    ]

    PAYMENT_STATUS = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]

    fullname = models.CharField(max_length=100)

    studentid = models.CharField(max_length=50)

    room_number = models.CharField(max_length=20)

    room_type = models.CharField(max_length=50)

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHODS
    )

    payment_status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS,
        default='pending'
    )

    payment_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.fullname} - Rs. {self.amount}"
# =========================================
# FACILITY
# =========================================

class Facility(models.Model):

    name = models.CharField(
        max_length=100
    )

    description = models.TextField()

    image = models.ImageField(
        upload_to='facilities/',
        blank=True,
        null=True
    )

    icon = models.CharField(
        max_length=100,
        default='fa-solid fa-building'
    )

    feature = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.name


# =========================================
# ADDITIONAL SERVICE
# =========================================

class AdditionalService(models.Model):

    name = models.CharField(
        max_length=100
    )

    description = models.TextField()

    icon = models.CharField(
        max_length=100,
        default='fa-solid fa-star'
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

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

    # Student Information
    name = models.CharField(
        max_length=100
    )

    room = models.CharField(
        max_length=20
    )

    phone = models.CharField(
        max_length=15
    )

    email = models.EmailField()

    # Complaint Information
    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES
    )

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default='medium'
    )

    subject = models.CharField(
        max_length=200
    )

    message = models.TextField()

    # Management Information
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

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
        ('3', '3 Months'),
        ('6', '6 Months'),
        ('9', '9 Months'),
        ('12', '12 Months'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('cancelled', 'Cancelled'),
    ]

    # =====================================
    # STUDENT INFORMATION
    # =====================================

    fullname = models.CharField(
        max_length=100
    )

    email = models.EmailField()

    phone = models.CharField(
        max_length=15
    )

    studentid = models.CharField(
        max_length=50
    )

    # =====================================
    # ROOM INFORMATION
    # =====================================

    roomtype = models.CharField(
        max_length=30,
        choices=ROOM_TYPES
    )

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    # =====================================
    # BOOKING INFORMATION
    # =====================================

    movein = models.DateField()

    duration = models.CharField(
        max_length=10,
        choices=DURATION_CHOICES
    )

    message = models.TextField(
        blank=True,
        null=True
    )

    # =====================================
    # BOOKING STATUS
    # =====================================

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    # =====================================
    # DATE / TIME
    # =====================================

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.fullname} - {self.roomtype}"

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

    # =====================================
    # CONTACT INFORMATION
    # =====================================

    name = models.CharField(
        max_length=100
    )

    email = models.EmailField()

    phone = models.CharField(
        max_length=15,
        blank=True,
        null=True
    )

    # =====================================
    # MESSAGE INFORMATION
    # =====================================

    subject = models.CharField(
        max_length=30,
        choices=SUBJECT_CHOICES
    )

    message = models.TextField()

    # =====================================
    # MESSAGE STATUS
    # =====================================

    is_replied = models.BooleanField(
        default=False
    )

    # =====================================
    # DATE / TIME
    # =====================================

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.name} - {self.subject}"

    from django.db import models


class signup(models.Model):

    fullname = models.CharField(max_length=100)
    username = models.CharField(max_length=50, unique=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    password = models.CharField(max_length=255)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username