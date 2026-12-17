# CodeAlpha Task 2 - Mini Social Media Platform

A Django-based mini social media application with user accounts, profiles, posts, comments, likes, and follow/unfollow.

## Features
- Register, login, and logout
- User profile pages
- Create and delete your own posts
- Comment on posts
- Like and unlike posts
- Follow and unfollow users
- Home feed with recent posts
- SQLite database for easy local setup

## Setup
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (optional but recommended):
   - Windows: `py -m venv venv` then `venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv venv` then `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Create the app migration: `python manage.py makemigrations network`
6. Create database tables: `python manage.py migrate`
7. Start the server: `python manage.py runserver`
8. Open `http://127.0.0.1:8000/`

## Demo workflow
- Register a new account.
- Create a post from the home page.
- Open another user's profile to follow them.
- Like posts and add comments.

## Notes
This is an educational internship task project. For production use, add stronger deployment settings, moderation, rate limiting, and secure media storage.
