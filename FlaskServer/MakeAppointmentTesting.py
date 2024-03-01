import unittest
import Server
import json

class MakeAppointmentTestCase(unittest.TestCase):

    def setUp(self):
        Server.app.testing = True
        self.app = Server.app.test_client()

    def test_make_appointment(self):
        response = self.app.post('/makeAppointment', json={
            'date': '2024-01-03',
            'time': '10:00',
            'doctor': 'Dr. Steve'
        })

        self.assertEqual(response.status_code, 201)
        self.assertIn('Appointment created successfully', response.json['message'])

if __name__ == '__main__':
    unittest.main()