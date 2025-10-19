#!/usr/bin/env python
import os
import sys
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from pages.models import Post, Comment

def create_test_data():
    print("Creating test posts...")
    
    # Create some test posts
    posts_data = [
        {
            'title': 'Welcome to Django Blog',
            'body': 'This is our first blog post. Django is a powerful web framework for Python that makes web development fast and secure.'
        },
        {
            'title': 'Learning Django Forms',
            'body': 'Django forms provide a powerful way to handle user input, validation, and rendering. They make it easy to create robust web applications.'
        },
        {
            'title': 'Database Models in Django',
            'body': 'Django ORM allows you to define your data structure using Python classes. It handles database operations automatically and provides a clean API.'
        }
    ]
    
    created_posts = []
    for post_data in posts_data:
        post, created = Post.objects.get_or_create(
            title=post_data['title'],
            defaults={'body': post_data['body']}
        )
        if created:
            print(f"Created post: {post.title}")
            created_posts.append(post)
        else:
            print(f"Post already exists: {post.title}")
            created_posts.append(post)
    
    # Create some test comments
    print("\nCreating test comments...")
    comments_data = [
        {
            'post': created_posts[0],
            'author': 'Alice Johnson',
            'text': 'Great introduction to Django! Looking forward to learning more.'
        },
        {
            'post': created_posts[0],
            'author': 'Bob Smith',
            'text': 'Django is indeed powerful. The admin interface is particularly impressive.'
        },
        {
            'post': created_posts[1],
            'author': 'Carol Davis',
            'text': 'Forms are one of my favorite Django features. So much functionality built-in!'
        }
    ]
    
    for comment_data in comments_data:
        comment, created = Comment.objects.get_or_create(
            post=comment_data['post'],
            author=comment_data['author'],
            text=comment_data['text']
        )
        if created:
            print(f"Created comment by {comment.author} on '{comment.post.title}'")
        else:
            print(f"Comment already exists by {comment.author}")
    
    print(f"\nTest data created successfully!")
    print(f"Total posts: {Post.objects.count()}")
    print(f"Total comments: {Comment.objects.count()}")

if __name__ == '__main__':
    create_test_data()


