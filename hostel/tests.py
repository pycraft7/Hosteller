from datetime import date
from django.test import TestCase
from django.urls import reverse
from .models import Room, Booking, Complaint, Visitor, Payment, ContactMessage


class PublicPagesAndValidationTests(TestCase):
    def setUp(self):
        self.room = Room.objects.create(
            room_name='Single Private Test',
            room_type='single',
            description='Quiet single room',
            beds=1,
            bathroom='attached',
            price=14500,
            available=True,
        )

    def test_public_pages_render_ok(self):
        for url_name in ('home_page', 'room', 'facilities', 'contact', 'book_room', 'complaint', 'visitor', 'payment'):
            res = self.client.get(reverse(url_name))
            self.assertEqual(res.status_code, 200, f"{url_name} returned {res.status_code}")

    def test_booking_valid_and_invalid_date(self):
        bad = self.client.post(reverse('book_room'), {
            'fullname': 'Ram',
            'phone': '9800000000',
            'movein': 'not-a-date',
        })
        self.assertEqual(bad.status_code, 302)
        self.assertEqual(Booking.objects.count(), 0)

        good = self.client.post(reverse('book_room'), {
            'fullname': 'Ram',
            'email': 'ram@example.com',
            'phone': '9800000000',
            'roomtype': 'Single Private Room',
            'gender': 'male',
            'movein': str(date.today()),
            'duration': '6 months',
        })
        self.assertEqual(good.status_code, 302)
        self.assertEqual(Booking.objects.count(), 1)

    def test_visitor_valid_and_invalid_date(self):
        bad = self.client.post(reverse('visitor'), {
            'visitor_name': 'Sita',
            'phone': '9800000001',
            'student': 'Ram',
            'visit_date': 'invalid',
        })
        self.assertEqual(bad.status_code, 302)
        self.assertEqual(Visitor.objects.count(), 0)

        good = self.client.post(reverse('visitor'), {
            'visitor_name': 'Sita',
            'phone': '9800000001',
            'student': 'Ram',
            'room': '204',
            'relation': 'parent',
            'visit_date': str(date.today()),
        })
        self.assertEqual(good.status_code, 302)
        self.assertEqual(Visitor.objects.count(), 1)

    def test_complaint_and_contact_create_records(self):
        self.client.post(reverse('complaint'), {
            'name': 'Ram',
            'room': '204',
            'subject': 'Light flicker',
            'message': 'Ceiling bulb flickers at night.',
            'category': 'electricity',
            'priority': 'high',
        })
        self.assertEqual(Complaint.objects.count(), 1)

        self.client.post(reverse('contact'), {
            'name': 'Hari',
            'email': 'hari@example.com',
            'subject': 'room',
            'message': 'Checking single room availability.',
        })
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_ajax_payment_validation_and_persistence(self):
        bad = self.client.post(
            reverse('payment'),
            {'fullname': 'Ram', 'amount': '-100', 'payment_method': 'esewa'},
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(bad.status_code, 400)

        good = self.client.post(
            reverse('payment'),
            {
                'fullname': 'Ram',
                'studentid': 'HST-204',
                'room_number': 'Room 204',
                'room_type': '2-Seater Sharing',
                'amount': '10500',
                'payment_method': 'fonepay',
            },
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(good.status_code, 200)
        self.assertTrue(good.json()['ok'])
        self.assertEqual(Payment.objects.count(), 1)
