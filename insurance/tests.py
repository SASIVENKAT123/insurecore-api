from django.test import TestCase

# Create your tests here.
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from .models import InsurancePlan, Policy


class PolicyAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username = "testuser",
            password = "TestPass123!"
        )
        self.plan = InsurancePlan.objects.create(
            name= "Test Health PLan",
            description = "Test Insurance plan",
            premium = 1500,
            coverage_amount = 50000000,
            duration_months = 12
        )

    def test_policy_list_requires_authentication(self):
        response = self.client.get("/api/policies/")

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

    def test_user_can_only_see_own_policies(self):
        another_user = User.objects.create_user(
            username="ravi",
            password="TestPass123!"
        )

        Policy.objects.create(
            policy_number="TEST-001",
            user=self.user,
            plan=self.plan,
            start_date="2026-12-01",
            end_date="2027-12-01",
            status="ACTIVE"
        )

        Policy.objects.create(
            policy_number="TEST-002",
            user=another_user,
            plan=self.plan,
            start_date="2026-12-01",
            end_date="2027-12-01",
            status="ACTIVE"
        )

        self.client.force_authenticate(user=self.user)

        response = self.client.get("/api/policies/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["policy_number"], "TEST-001")


    def test_authenticated_user_can_create_policy(self):
        self.client.force_authenticate(user=self.user)
        data ={
            "policy_number":"TEST-003",
            "plan":self.plan.id,
            "start_date":"2026-12-01",
            "end_date":"2027-12-01",
            "status":"PENDING"
        }

        response = self.client.post(
            "/api/policies/",
            data,
            format = "json"
        )
        self.assertEqual(response.status_code,status.HTTP_201_CREATED)
        created_policy = Policy.objects.get(
            policy_number="TEST-003"
        )
        self.assertEqual(created_policy.user,self.user)


    def test_invalid_policy_dates_are_rejected(self):
        self.client.force_authenticate(user=self.user)
        data = {
            "policy_number":"TEST-004",
            "plan":self.plan.id,
            "start_date":"2026-12-01",
            "end_date":"2026-11-01",
            "status":"PENDING"
        }

        response= self.client.post(
            "/api/policies/",
            data,
            format = "json"
        )

        self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST)
        self.assertFalse(
            Policy.objects.filter(
                policy_number="TEST-004"
            ).exists()
        )


    def test_duplicate_policy_number_is_rejected(self):
        self.client.force_authenticate(user=self.user)


        Policy.objects.create(
            policy_number = "TEST-005",
            user=self.user,
            plan = self.plan,
            start_date = "2026-12-01",
            end_date = "2027-12-01",
            status = "ACTIVE"
        )

        data = {
            "policy_number":"TEST-005",
            "plan":self.plan.id,
            "start_date":"2026-12-01",
            "end_date":"2027-12-01",
            "status":"PENDING"
        }

        response = self.client.post(
            "/api/policies/",
            data,
            format = "json"
        )
        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertEqual(
            Policy.objects.filter(policy_number="TEST-005").count(),1
        )


    def test_user_cannot_retreive_another_users_policy(self):
        another_user = User.objects.create_user(
            username = "testuser3",
            password="TestPass123!"
        )
        policy = Policy.objects.create(
            policy_number = "TEST-006",
            user = another_user,
            plan = self.plan,
            start_date = "2026-12-01",
            end_date = "2027-12-10",
            status = "ACCTIVE"
        )
        self.client.force_authenticate(user=self.user)
        response= self.client.get(
            f"/api/policies/{policy.id}/"
        )
        self.assertEqual(
            response.status_code,status.HTTP_404_NOT_FOUND
        )


    def test_user_cannot_update_another_users_policy(self):
        another_user = User.objects.create_user(
            username = "testuser3",
            password="TestPass123!"
        )

        policy = Policy.objects.create(
            policy_number = "TEST-007",
            user = another_user,
            plan = self.plan,
            start_date = "2026-12-01",
            end_date = "2027-12-01",
            status = "ACTIVE"
        )
        self.client.force_authenticate(user=self.user)
        response = self.client.patch(
            f"/api/policies/{policy.id}/",
            {"status":"CANCELLED"},
            format = "json"
        )
        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )
        policy.refresh_from_db()
        self.assertEqual(policy.status,"ACTIVE")


    def test_user_cannot_delete_another_users_policy(self):
        another_user = User.objects.create_user(
            username="ravi",
            password="TestPass123!"
        )

        policy = Policy.objects.create(
            policy_number="TEST-008",
            user=another_user,
            plan=self.plan,
            start_date="2026-12-01",
            end_date="2027-12-01",
            status="ACTIVE"
        )

        self.client.force_authenticate(user=self.user)

        response = self.client.delete(
            f"/api/policies/{policy.id}/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )

        self.assertTrue(
            Policy.objects.filter(id=policy.id).exists()
        )
    def test_anyone_can_retrieve_insurance_plans(self):
        response = self.client.get("/api/plans/")

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertGreaterEqual(len(response.data), 1)


    def test_anonymous_user_cannot_create_plans(self):
        data = {
            "name":"New Health plan",
            "description":"Test plan",
            "premium":"20000",
            "coverage_amount":"50000000.00",
            "duration_months":12,
            "is_active":True
        }

        response = self.client.post(
            "/api/plans/",
            data,
            format = "json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

    def test_normal_user_cannot_create_plans(self):
        self.client.force_authenticate(user=self.user)

        data = {
            "name":"New Health plan",
            "description":"Test plan",
            "premium":"20000",
            "coverage_amount":"50000000.00",
            "duration_months":12,
            "is_active":True
        }


        response = self.client.post(
            "/api/plans/",
            data,
            format = "json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )


    def test_staff_user_can_create_plan(self):
        staff_user= User.objects.create_user(
            username="admin",
            password="TestPass123!",
            is_staff=True
        )

        self.client.force_authenticate(user=staff_user)

        data= {
            "name":"Premium Health Plan",
            "description":"Premium Insurance plan",
            "premium":"2000",
            "coverage_amount":"3324232342.00",
            "duration_months":12,
            "is_active":True
        }

        response =self.client.post(
            "/api/plans/",
            data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

    def test_anonymous_user_can_view_plans(self):
        response=self.client.get(
            "/api/plans/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )