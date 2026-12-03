from django.test import TestCase

# Create your tests here.

from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status


class RegistrationAPITest(APITestCase):
    def test_user_can_register(self):

        data={
            "username":"newtestuser",
            "email":"customer@gmail.com",
            "password":"StrongPass@123!"
        }

        response = self.client.post(
            "/api/accounts/register/",
            data,
            format ="json"
        )
        # print(response.data)

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )
        self.assertTrue(
            User.objects.filter(username="newtestuser").exists()
        )

    def test_password_is_hashed(self):
        data={
            "username":"tejtest",
            "email":"tej123@example.com",
            "password":"StronPass123!"
        }

        self.client.post(
            "/api/accounts/register/",
            data,
            format="json"
        )

        user = User.objects.get(username="tejtest")

        self.assertNotEqual(
            user.password,
            "StronPass123!"
        )
        self.assertTrue(
            user.check_password("StronPass123!")
        )

    def test_password_is_not_returned(self):
        data={
            "username":"secureuser",
            "email":"secureuser@example.com",
            "password":"StrongPass123!"
        }

        response= self.client.post(
            "/api/accounts/register/",
            data,
            format="json"
        )

        self.assertNotIn("password",response.data)

    def test_duplicate_username_is_rejected(self):
        User.objects.create_user(
            username="existinguser",
            email="existing@example.com",
            password="StrongPass123!"
        )
        data = {
            "username": "existinguser",
            "email": "another@example.com",
            "password": "StrongPass123!"
        }

        response = self.client.post(
            "/api/accounts/register/",
            data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    def test_duplicate_email_is_rejected(self):
        User.objects.create_user(
            username="existinguser",
            email="existinguser@gmail.com",
            password="StrongPass123!"
        )

        data = {
            "username":"anotheruser",
            "email":"existinguser@gmail.com",
            "password":"StrongPass123!"
        }

        response = self.client.post(
            "/api/accounts/register/",
            data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )


    def test_weak_password_is_rejected(self):
        data={
            "username":"weakuser",
            "email":"weak@gmail.com",
            "password":"123"
        }

        response=self.client.post(
            "/api/accounts/register/",
            data,
            format="json"
        )


        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )
