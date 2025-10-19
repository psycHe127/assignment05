from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.messages import get_messages
from .models import Post, Comment
from .forms import CommentForm

class CommentFormTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.post = Post.objects.create(
            title="Test Post",
            body="This is a test post body content."
        )
    
    def test_comment_form_valid_data(self):
        """Test that valid comment data is processed correctly"""
        form_data = {
            'author': 'John Doe',
            'text': 'This is a valid comment with enough content.'
        }
        form = CommentForm(data=form_data)
        self.assertTrue(form.is_valid())
    
    def test_comment_form_invalid_data(self):
        """Test that invalid comment data is rejected"""
        form_data = {
            'author': 'A',  # Too short
            'text': 'Hi'    # Too short
        }
        form = CommentForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('author', form.errors)
        self.assertIn('text', form.errors)
    
    def test_comment_submission_with_csrf(self):
        """Test that comment submission works with CSRF token"""
        response = self.client.get(reverse('post_view', kwargs={'pk': self.post.pk}))
        self.assertEqual(response.status_code, 200)
        
        # Submit a comment
        form_data = {
            'author': 'Jane Doe',
            'text': 'This is a test comment with sufficient content.'
        }
        response = self.client.post(reverse('post_view', kwargs={'pk': self.post.pk}), form_data)
        
        # Should redirect after successful submission
        self.assertEqual(response.status_code, 302)
        
        # Check that comment was created
        self.assertEqual(Comment.objects.count(), 1)
        comment = Comment.objects.first()
        self.assertEqual(comment.author, 'Jane Doe')
        self.assertEqual(comment.text, 'This is a test comment with sufficient content.')
        self.assertEqual(comment.post, self.post)
    
    def test_comment_submission_without_csrf_fails(self):
        """Test that comment submission without CSRF token fails"""
        self.client = Client(enforce_csrf_checks=True)
        
        form_data = {
            'author': 'Jane Doe',
            'text': 'This is a test comment with sufficient content.'
        }
        
        # This should fail due to missing CSRF token
        response = self.client.post(reverse('post_view', kwargs={'pk': self.post.pk}), form_data)
        self.assertEqual(response.status_code, 403)  # CSRF Forbidden
        
        # No comment should be created
        self.assertEqual(Comment.objects.count(), 0)
    
    def test_comment_form_error_display(self):
        """Test that form errors are properly displayed"""
        form_data = {
            'author': 'A',  # Too short
            'text': 'Hi'    # Too short
        }
        response = self.client.post(reverse('post_view', kwargs={'pk': self.post.pk}), form_data)
        
        # Should stay on the same page with errors
        self.assertEqual(response.status_code, 200)
        
        # Check that error messages are in the response
        self.assertContains(response, 'Author name must be at least 2 characters long.')
        self.assertContains(response, 'Comment must be at least 5 characters long.')
        
        # No comment should be created
        self.assertEqual(Comment.objects.count(), 0)
