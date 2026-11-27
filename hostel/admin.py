from django.contrib import admin
from .models import (
    Home,
    Room,
    Visitor,
    Payment,
    Facility,
    AdditionalService,
    Complaint,
    Booking,
    ContactMessage,
    Notice,
    signup,
)

# =========================================
# HOME ADMIN
# =========================================

@admin.register(Home)
class HomeAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'description',
        'background_image',
    )

    search_fields = (
        'title',
        'description',
    )


# =========================================
# ROOM ADMIN
# =========================================

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):

    list_display = (
        'room_name',
        'room_type',
        'beds',
        'bathroom',
        'price',
        'available',
        'created_at',
    )

    list_filter = (
        'room_type',
        'bathroom',
        'available',
    )

    search_fields = (
        'room_name',
        'room_type',
        'description',
    )

    list_editable = (
        'price',
        'available',
    )

    ordering = (
        '-created_at',
    )

    readonly_fields = (
        'created_at',
    )


# =========================================
# VISITOR ADMIN
# =========================================

@admin.register(Visitor)
class VisitorAdmin(admin.ModelAdmin):

    list_display = (
        'visitor_name',
        'phone',
        'student',
        'room',
        'relation',
        'visit_date',
        'created_at',
    )

    list_filter = (
        'relation',
        'visit_date',
    )

    search_fields = (
        'visitor_name',
        'student',
        'phone',
        'room',
    )

    readonly_fields = (
        'created_at',
    )

    ordering = (
        '-created_at',
    )


# =========================================
# PAYMENT ADMIN
# =========================================

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):

    list_display = (
        'fullname',
        'studentid',
        'room_number',
        'room_type',
        'amount',
        'payment_method',
        'payment_status',
        'payment_date',
    )

    list_filter = (
        'payment_method',
        'payment_status',
        'room_type',
        'payment_date',
    )

    search_fields = (
        'fullname',
        'studentid',
        'room_number',
    )

    list_editable = (
        'payment_status',
    )

    readonly_fields = (
        'payment_date',
    )

    ordering = (
        '-payment_date',
    )


# =========================================
# FACILITY ADMIN
# =========================================

@admin.register(Facility)
class FacilityAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'feature',
        'is_active',
        'created_at',
    )

    list_filter = (
        'is_active',
    )

    search_fields = (
        'name',
        'description',
    )

    list_editable = (
        'is_active',
    )

    readonly_fields = (
        'created_at',
    )

    ordering = (
        'id',
    )


# =========================================
# ADDITIONAL SERVICE ADMIN
# =========================================

@admin.register(AdditionalService)
class AdditionalServiceAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'icon',
        'is_active',
        'created_at',
    )

    list_filter = (
        'is_active',
    )

    search_fields = (
        'name',
        'description',
    )

    list_editable = (
        'is_active',
    )

    readonly_fields = (
        'created_at',
    )

    ordering = (
        'id',
    )


# =========================================
# COMPLAINT ADMIN
# =========================================

@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'room',
        'category',
        'priority',
        'status',
        'created_at',
    )

    list_filter = (
        'category',
        'priority',
        'status',
        'created_at',
    )

    search_fields = (
        'name',
        'room',
        'phone',
        'email',
        'subject',
        'message',
    )

    list_editable = (
        'status',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    ordering = (
        '-created_at',
    )

    # =========================================
# BOOKING ADMIN
# =========================================

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):

    list_display = (
        'fullname',
        'studentid',
        'roomtype',
        'gender',
        'movein',
        'duration',
        'status',
        'created_at',
    )

    list_filter = (
        'roomtype',
        'gender',
        'duration',
        'status',
        'movein',
        'created_at',
    )

    search_fields = (
        'fullname',
        'email',
        'phone',
        'studentid',
    )

    list_editable = (
        'status',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    ordering = (
        '-created_at',
    )

    # =========================================
# CONTACT MESSAGE ADMIN
# =========================================

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'email',
        'phone',
        'subject',
        'is_replied',
        'created_at',
    )

    list_filter = (
        'subject',
        'is_replied',
        'created_at',
    )

    search_fields = (
        'name',
        'email',
        'phone',
        'message',
    )

    list_editable = (
        'is_replied',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    ordering = (
        '-created_at',
    )

   


@admin.register(signup)
class SignupAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "fullname",
        "username",
        "email",
        "phone",
        "created_at",
    )

    search_fields = (
        "fullname",
        "username",
        "email",
        "phone",
    )

    list_filter = ("created_at",)
    ordering = ("-created_at",)


@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_active', 'created_at')
    list_filter = ('category', 'is_active', 'created_at')
    search_fields = ('title', 'message')
    list_editable = ('is_active',)
    ordering = ('-created_at',)
