from datetime import date
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from hostel.models import Booking
from .models import UserProfile


class AccountsAndDashboardTests(TestCase):
    def setUp(self):
        self.password = 'StrongPass123!'
        self.user = User.objects.create_user(
            username='student1',
            email='student1@example.com',
            password=self.password,
            first_name='Suman',
        )
        UserProfile.objects.create(user=self.user, phone='9800000000', wing='boys', room_number='Room 204')

    def test_dashboard_requires_login(self):
        res = self.client.get(reverse('dashboard'))
        self.assertEqual(res.status_code, 302)
        self.assertIn('/accounts/login/', res.url)

    def test_login_and_authenticated_redirect(self):
        res = self.client.post(reverse('login'), {
            'email': 'student1@example.com',
            'password': self.password,
            'remember': '1',
        })
        self.assertRedirects(res, reverse('dashboard'))

        # Logged-in users hitting login/signup are redirected to dashboard
        self.assertRedirects(self.client.get(reverse('login')), reverse('dashboard'))
        self.assertRedirects(self.client.get(reverse('signup')), reverse('dashboard'))

    def test_profile_update_and_booking_cancel(self):
        self.client.force_login(self.user)

        res = self.client.post(reverse('update_profile'), {
            'fullname': 'Suman Shrestha',
            'phone': '9811111111',
            'college': 'KMC',
            'student_id': 'HST-204',
            'wing': 'boys',
            'room_number': 'Room 204',
            'guardian_name': 'Hari Shrestha',
            'guardian_phone': '9822222222',
            'home_address': 'Pokhara',
        })
        self.assertEqual(res.status_code, 302)
        self.user.refresh_from_db()
        self.assertEqual(self.user.first_name, 'Suman Shrestha')
        self.assertEqual(self.user.userprofile.college, 'KMC')

        booking = Booking.objects.create(
            user=self.user,
            fullname='Suman',
            email=self.user.email,
            phone='9811111111',
            roomtype='2-Seater Sharing',
            movein=date.today(),
            status='pending',
        )
        cancel_res = self.client.post(reverse('cancel_booking', args=[booking.id]))
        self.assertEqual(cancel_res.status_code, 302)
        booking.refresh_from_db()
        self.assertEqual(booking.status, 'cancelled')
