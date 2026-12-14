from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from .models import Topic, Entry
from .forms import TopicForm, EntryForm


class TopicModelTests(TestCase):
    '''Topic model tests.'''

    def setUp(self):
        
        self.user = User.objects.create_user(
            username='test_user',
            password='test_pass_123'
        )

        self.topic = Topic.objects.create(
            text='Django',
            owner=self.user
        )

    def test_topic_creation(self):
        '''Test topic creation.'''

        self.assertEqual(self.topic.text, 'Django')
        self.assertEqual(self.topic.owner, self.user)
        self.assertIsNotNone(self.topic.date_added)

    def test_topic_str_method(self):
        '''Test if str method returns topic text.'''

        self.assertEqual(str(self.topic), 'Django')


class EntryModelTests(TestCase):
    '''Entry model tests.'''

    def setUp(self):

        self.text = 'Django is a Python framework that makes it easier to create web sites using Python.' 
        
        self.user = User.objects.create_user(
            username='test_user',
            password='test_pass_123'
        )

        self.topic = Topic.objects.create(
            text='Django',
            owner=self.user
        )

        self.entry = Entry.objects.create(
            text=self.text,
            topic=self.topic
        )

    def test_entry_creation(self):
        '''Test entry creation.'''

        self.assertEqual(self.entry.text, self.text)
        self.assertEqual(self.entry.topic, self.topic)
        self.assertIsNotNone(self.entry.date_added)

    def test_entry_str_method(self):
        '''Test if str method returns entry text.'''

        self.assertEqual(str(self.entry), self.entry.text[:50] + '...')

    def test_short_entry_text(self):
        '''Test if str method returns entry text when it is shorter than 50 characters.'''

        short_text = 'Short entry text.'
        short_entry = Entry.objects.create(
            text=short_text,
            topic=self.topic
        )

        self.assertEqual(str(short_entry), short_text)


class ViewTests(TestCase):
    '''Views tests.'''

    def setUp(self):

        self.user1 = User.objects.create_user(
            username='test_user1',
            password='test_user1_pass'
        )

        self.user2 = User.objects.create_user(
            username='test_user2',
            password='test_user2_pass'
        )

        self.topic = Topic.objects.create(
            text='Django',
            owner=self.user1
        )

        self.entry = Entry.objects.create(
            text='Django is a Python framework that makes it easier to create web sites using Python.',
            topic=self.topic
        )

    def test_user_can_create_topic(self):
        '''Test that user can create a topic.'''

        self.client.force_login(self.user1)

        url = reverse(
            'learning_logs:new_topic',
        )

        response = self.client.post(url, {
                'text': 'Python',
            })

        self.assertRedirects(response, reverse('learning_logs:topics'))
        self.assertTrue(Topic.objects.filter(text='Python', owner=self.user1).exists())

    def test_user_cannot_access_another_users_topic(self):
        '''Test that a user cannot get access to the other users topics.'''

        self.client.force_login(self.user2)

        url = reverse(
            'learning_logs:topic',
            args=[self.topic.id]
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)

    def test_user_can_access_own_topic(self):
        '''Test that a user can access their own topics.'''

        self.client.force_login(self.user1)

        url = reverse(
            'learning_logs:topic',
            args=[self.topic.id]
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)

    def test_user_can_delete_own_topic(self):
        '''Test that a user can delete their own topic.'''

        self.client.force_login(self.user1)

        url = reverse(
            'learning_logs:delete_topic',
            args=[self.topic.id]
        )

        response = self.client.post(url)

        self.assertRedirects(response, reverse('learning_logs:topics'))
        self.assertFalse(Topic.objects.filter(id=self.topic.id).exists())
        self.assertFalse(Entry.objects.filter(topic=self.topic).exists())

    def test_user_cannot_delete_other_users_topic(self):
        '''Test that a user can't delete another user's topic.'''

        self.client.force_login(self.user2)

        url = reverse(
            'learning_logs:delete_topic',
            args=[self.topic.id]
        )

        response = self.client.post(url)

        self.assertEqual(response.status_code, 404)
        self.assertTrue(Topic.objects.filter(id=self.topic.id).exists())

    def test_user_can_create_entry(self):
        '''Test that user can create an entry.'''
        self.client.force_login(self.user1)

        url = reverse(
            'learning_logs:new_entry',
            args=[self.topic.id]
        )

        response = self.client.post(url, {
            'text': 'I am learning how to test Django applications.'
        })

        self.assertRedirects(response, reverse('learning_logs:topic', args=[self.topic.id]))
        self.assertTrue(Entry.objects.filter(
            topic=self.topic,
            text='I am learning how to test Django applications.'
        ).exists())

    def test_user_cannot_create_entry_in_another_users_topic(self):
        '''Test that a user cannot create an entry in another user's topic.'''
        self.client.force_login(self.user2)
        url = reverse('learning_logs:new_entry', args=[self.topic.id])
        entry_text = 'I am learning how to test Django applications.'
        response = self.client.post(url, {
            'text': entry_text
        })
        self.assertEqual(response.status_code, 404)
        self.assertFalse(Entry.objects.filter(text=entry_text).exists())

    def test_user_can_delete_own_entry(self):
        '''Test that a user can delete their own entry.'''

        self.client.force_login(self.user1)

        url = reverse(
            'learning_logs:delete_entry',
            args=[self.entry.id]
        )

        response = self.client.post(url)

        self.assertRedirects(response, reverse('learning_logs:topic', args=[self.topic.id]))
        self.assertFalse(Entry.objects.filter(id=self.entry.id).exists())

    def test_user_cannot_delete_other_users_entry(self):
        '''Test that a user can't delete another user's entry.'''

        self.client.force_login(self.user2)

        url = reverse(
            'learning_logs:delete_entry',
            args=[self.entry.id]
        )

        response = self.client.post(url)

        self.assertEqual(response.status_code, 404)
        self.assertTrue(Entry.objects.filter(id=self.entry.id).exists())

    def test_user_can_edit_own_entry(self):
        '''Test that user can edit his own entry.'''

        self.client.force_login(self.user1)

        url = reverse(
            'learning_logs:edit_entry',
            args=[self.entry.id]
        )

        new_text = 'Updated Django entry'
        response = self.client.post(url, {'text': new_text})

        self.assertRedirects(response, reverse(
            'learning_logs:topic',
            args=[self.topic.id]
        ))

        updated_entry = Entry.objects.get(id=self.entry.id)
        self.assertEqual(updated_entry.text, new_text)

    def test_user_cannot_edit_others_user_entry(self):
        '''Test that user cannot edit others users entry.'''

        self.client.force_login(self.user2)

        url = reverse(
            'learning_logs:edit_entry',
            args=[self.entry.id]
        )

        new_text = 'Updated Django entry'
        response = self.client.post(url, {'text': new_text})
        entry = Entry.objects.get(id=self.entry.id)
        self.assertEqual(response.status_code, 404)
        self.assertEqual(entry.text, self.entry.text)

    def test_anonymous_user_cannot_access_topics(self):
        '''Test that anonymous users are redirected to the login page.'''
        url = reverse('learning_logs:topics')
        response = self.client.get(url)
        expected_url = f"{reverse('accounts:login')}?next={url}"
        self.assertRedirects(response, expected_url)

    def test_anonymous_user_cannot_create_topic(self):
        '''Test that anonymous users cannot create topic and are redirected to the login page.'''
        url = reverse('learning_logs:new_topic')
        response = self.client.get(url)
        expected_url = f"{reverse('accounts:login')}?next={url}"
        self.assertRedirects(response, expected_url)

    def test_anonymous_user_cannot_access_topic(self):
        '''Test that anonymous users cannot access topic and are redirected to the login page.'''
        url = reverse('learning_logs:topic', args=[self.topic.id])
        response = self.client.get(url)
        expected_url = f"{reverse('accounts:login')}?next={url}"
        self.assertRedirects(response, expected_url)

    def test_anonymous_user_cannot_create_entry(self):
        '''Test that anonymous users cannot create entry and are redirected to the login page.'''
        url = reverse('learning_logs:new_entry', args=[self.topic.id])
        response = self.client.get(url)
        expected_url = f"{reverse('accounts:login')}?next={url}"
        self.assertRedirects(response, expected_url)

    def test_anonymous_user_cannot_post_new_topic(self):
        '''Test that anonymous users cannot create an topic.'''
        url = reverse('learning_logs:new_topic')
        response = self.client.post(url, {'text': 'Unauthorized topic'})
        expected_url = f"{reverse('accounts:login')}?next={url}"
        self.assertRedirects(response, expected_url)
        self.assertFalse(Topic.objects.filter(text='Unauthorized topic').exists())

    def test_anonymous_user_cannot_post_new_entry(self):
        '''Test that anonymous users cannot create an entry.'''
        url = reverse('learning_logs:new_entry', args=[self.topic.id])
        response = self.client.post(url, {'text': 'Unauthorized entry'})
        expected_url = f"{reverse('accounts:login')}?next={url}"
        self.assertRedirects(response, expected_url)
        self.assertFalse(Entry.objects.filter(text='Unauthorized entry').exists())

    def test_anonymous_user_cannot_post_edit_entry(self):
        '''Test that anonymous users cannot edit an entry.'''
        url = reverse('learning_logs:edit_entry', args=[self.entry.id])
        new_text = 'Unauthorized edit entry text'
        response = self.client.post(url, {'text': new_text})
        expected_url = f"{reverse('accounts:login')}?next={url}"
        self.assertRedirects(response, expected_url)
        entry = Entry.objects.get(id=self.entry.id)
        self.assertEqual(entry.text, self.entry.text)

    def test_anonymous_user_cannot_delete_topic(self):
        '''Test that anonymous users cannot delete topic.'''
        url = reverse('learning_logs:delete_topic', args=[self.topic.id])
        response = self.client.post(url)
        expected_url = f"{reverse('accounts:login')}?next={url}"
        self.assertRedirects(response, expected_url)
        self.assertTrue(Topic.objects.filter(id=self.topic.id).exists())

    def test_anonymous_user_cannot_delete_entry(self):
        '''Test that anonymous users cannot delete an entry.'''
        url = reverse('learning_logs:delete_entry', args=[self.entry.id])
        response = self.client.post(url)
        expected_url = f"{reverse('accounts:login')}?next={url}"
        self.assertRedirects(response, expected_url)
        self.assertTrue(Entry.objects.filter(id=self.entry.id).exists())


class FormsTest(TestCase):
    '''Forms tests.'''

    def test_valid_topic_form(self):
        form = TopicForm(data = {'text': 'Valid topic'})
        self.assertTrue(form.is_valid())

    def test_invalid_topic_form(self):
        form = TopicForm(data={'text': '   '})
        self.assertFalse(form.is_valid())
        self.assertIn('text', form.errors)

    def test_valid_entry_form(self):
        form = EntryForm(data = {'text': 'Valid topic'})
        self.assertTrue(form.is_valid())

    def test_invalid_entry_form(self):
        form = EntryForm(data={'text': ''})
        self.assertFalse(form.is_valid())
        self.assertIn('text', form.errors)

        
