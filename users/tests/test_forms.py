import secrets

from django.test import TestCase

from users.forms import UserForm


class UserFormTest(TestCase):

    def test_form_valid(self):
        password = secrets.token_hex(16)
        data = {
            "username": "Joao",
            "password1": password,
            "password2": password,
            "email": "teste@email.com",
            "first_name": "joao",
            "last_name": "silva",
            "sexo": 0
        }

        form = UserForm(data=data)
        self.assertTrue(form.is_valid())