from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Post, Comment


class PostModelTest(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='testuser',
            password='password123'
        )
        self.post = Post.objects.create(
            author=self.user,
            title='Artikel Pengujian',
            text='Isi artikel'
        )

    def test_post_title(self):
        self.assertEqual(self.post.title, 'Artikel Pengujian')

    def test_publish_post(self):
        self.post.publish()
        self.assertIsNotNone(self.post.published_date)


class CommentModelTest(TestCase):
    def test_approve_comment(self):
        user = get_user_model().objects.create_user(
            username='testuser',
            password='password123'
        )
        post = Post.objects.create(
            author=user,
            title='Artikel',
            text='Isi artikel'
        )
        comment = Comment.objects.create(
            post=post,
            author='Alya',
            text='Komentar pengujian'
        )
        comment.approve()
        self.assertTrue(comment.approved_comment)
