import secrets

from django.test import TestCase

from users.models import CustomUser


# Create your tests here.
class UserModelTest(TestCase):
    
    @classmethod
    def setUpTestData(cls):
        password_joao = secrets.token_hex(8)
        password_maria = secrets.token_hex(8)
        password_xpto = secrets.token_hex(8)
        cls.joao = CustomUser.objects.create(username='joao', first_name='Joao', last_name='Silva', password=password_joao , sexo=CustomUser.MASCULINO)
        cls.maria = CustomUser.objects.create(username='maria', first_name="Maria", last_name="Silva", password=password_maria, sexo=CustomUser.FEMININO)
        cls.xpto = CustomUser.objects.create(username='xpto', first_name="XPTO", last_name="Silva", password=password_xpto, sexo=CustomUser.OUTRO)

    def test_user_sex_choices(self):
        print(self.joao.sexo)
        print(self.maria.sexo)
        print(self.xpto.sexo)
        self.assertEqual(self.joao.sexo, CustomUser.MASCULINO)
        self.assertEqual(self.maria.sexo, CustomUser.FEMININO)
        self.assertEqual(self.xpto.sexo, CustomUser.OUTRO)

    def test_get_sexo_display(self):
        """Verifica se o método get_sexo_display retorna o valor correto"""
        self.assertEqual(self.joao.get_sexo_display(), 'Masculino')
        self.assertEqual(self.maria.get_sexo_display(), 'Feminino')
        self.assertEqual(self.xpto.get_sexo_display(), 'Outro')

    def test_invalid_sexo(self):
        """Tenta criar um usuário com valor de sexo inválido e espera erro"""
        from django.core.exceptions import ValidationError
        password_wrong = secrets.token_hex(8)
        user = CustomUser(first_name='Teste', last_name='Erro',password=password_wrong, username="fail", sexo='oxe')
        with self.assertRaises(ValidationError):
            user.full_clean()  # full_clean valida o model contra os choices

