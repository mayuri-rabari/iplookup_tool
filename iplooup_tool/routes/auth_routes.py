from flask import Blueprint, render_template, redirect, url_for, request, session
from models.user import users_db

auth_routes = Blueprint('auth', __name__)

@auth_routes.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users_db and users_db[username] == password:
            session['user'] = username
            return redirect(url_for('public.home'))
        return "Login failed"
    return render_template('login.html')

@auth_routes.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('public.home'))