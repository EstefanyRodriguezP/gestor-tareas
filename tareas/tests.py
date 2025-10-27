from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from . import store

# Create your tests here.
class TareasInMemoryTests(TestCase):
    def setUp(self):
        # limpiar el store para evitar contaminación entre tests
        store.TASKS_STORE.clear()
        self.client = Client()
        self.u1 = User.objects.create_user(username='alice', password='pass12345')
        self.u2 = User.objects.create_user(username='bob', password='pass12345')

    def tearDown(self):
        # asegurar limpieza
        store.TASKS_STORE.clear()

    def test_lista_vacia_para_nuevo_usuario(self):
        self.client.login(username='alice', password='pass12345')
        resp = self.client.get(reverse('tareas:lista'))
        self.assertEqual(resp.status_code, 200)
        # si no hay tareas, el template muestra texto que indique ausencia
        self.assertContains(resp, 'No tienes tareas aún')

    def test_agregar_tarea_via_view(self):
        self.client.login(username='alice', password='pass12345')
        resp = self.client.post(reverse('tareas:agregar'), {'title': 't1', 'description': 'd1'})
        # debe redirigir a la lista tras crear
        self.assertEqual(resp.status_code, 302)
        tareas = store.list_tasks_for_user('alice')
        self.assertTrue(any(t['title'] == 't1' and t['description'] == 'd1' for t in tareas))

    def test_eliminar_tarea_via_view(self):
        # crear tarea directa en store
        t = store.add_task_for_user('alice', 'to-delete', 'xyz')
        self.client.login(username='alice', password='pass12345')
        # primero confirmar GET a la página de confirmación
        resp_get = self.client.get(reverse('tareas:eliminar', args=[t['id']]))
        self.assertEqual(resp_get.status_code, 200)
        # confirmar POST para eliminar
        resp_post = self.client.post(reverse('tareas:eliminar', args=[t['id']]))
        self.assertEqual(resp_post.status_code, 302)
        self.assertIsNone(store.get_task_for_user('alice', t['id']))

    def test_un_usuario_no_ve_tareas_de_otro(self):
        # Alice agrega tarea
        store.add_task_for_user('alice', 'privada', 'solo alice')
        # Bob inicia sesión y revisa lista
        self.client.login(username='bob', password='pass12345')
        resp = self.client.get(reverse('tareas:lista'))
        self.assertEqual(resp.status_code, 200)
        # la tarea de alice no debe aparecer en la vista de bob
        self.assertNotContains(resp, 'privada')

    def test_registro_login_logout_endpoints(self):
        # Registro (usar el formulario de registro)
        resp_reg = self.client.post(reverse('tareas:register'), {
            'username': 'charlie',
            'password1': 'complexpass123',
            'password2': 'complexpass123',
        })
        # redirige al login y crea usuario
        self.assertIn(resp_reg.status_code, (200,302))
        self.assertTrue(User.objects.filter(username='charlie').exists())

        # Login con el nuevo usuario
        resp_login = self.client.post(reverse('tareas:login_view'), {
            'username': 'charlie',
            'password': 'complexpass123'
        })
        # login normalmente redirige a la lista (302)
        self.assertIn(resp_login.status_code, (200,302))

        # Logout
        self.client.login(username='charlie', password='complexpass123')
        resp_logout = self.client.get(reverse('tareas:logout_view'))
        self.assertIn(resp_logout.status_code, (200,302))