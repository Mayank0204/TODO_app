from flask import Blueprint, render_template, request, redirect, url_for, flash, session


auth_bp = Blueprint('auth', __name__)

REGISTERED_USERS = {}

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username and password:
            REGISTERED_USERS[username] = password
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('auth.login'))
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if username in REGISTERED_USERS and REGISTERED_USERS[username] == password:
            session['user'] = username
            flash('Login successful!', 'success')
            return redirect(url_for('tasks.view_tasks'))
        else:
            flash('Invalid username or password. Please try again.', 'danger')

    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    session.pop('user', None)
    flash('Logout successful!', 'info')
    return redirect(url_for('auth.login'))
