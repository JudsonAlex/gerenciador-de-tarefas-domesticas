from django.test import TestCase

from users.forms import UserForm


class UserFormTest(TestCase):

    def test_form_valid(self):
        data = {
            "username": "Joao",
            "password1": "aksdjlakdjfs6d5f4s3d21v3xzc4v6sd5f4",
            "password2": "aksdjlakdjfs6d5f4s3d21v3xzc4v6sd5f4",
            "email": "teste@email.com",
            "first_name": "joao",
            "last_name": "silva",
            "sexo": 0
        }

        form = UserForm(data=data)
        self.assertTrue(form.is_valid())