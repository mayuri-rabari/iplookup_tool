# auth/login.py

from flask import Blueprint, request, render_template, session, redirect, url_for

auth_bp = Blueprint('auth_bp', __name__)

# Dummy user
USERS = {
    'admin': 'admin123'
}

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        uname = request.form['username']
        pwd = request.form['password']
        if uname in USERS and USERS[uname] == pwd:
            session['user'] = uname
            return redirect('/dashboard')
        return render_template('login.html', error="Invalid credentials")
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect('/')
