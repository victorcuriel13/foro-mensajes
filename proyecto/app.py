from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy

from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///foro.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

from models import User, Message, db
db.init_app(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

@app.route('/')
def index():
    if current_user.is_authenticated:
        messages = Message.query.order_by(Message.created_at.desc()).all()
    else:
        messages = Message.query.order_by(Message.created_at.desc()).limit(3).all()
    return render_template('index.html', messages=messages)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        import re
        if not email or not password:
            flash('Email y contraseña requeridos.')
            return redirect(url_for('register'))
        if User.query.filter_by(email=email).first():
            flash('El email ya está registrado.')
            return redirect(url_for('register'))
        # Validación de contraseña: mínimo una mayúscula y un carácter especial
        if not re.search(r'[A-Z]', password) or not re.search(r'[^A-Za-z0-9]', password):
            flash('La contraseña debe tener al menos una mayúscula y un carácter especial.')
            return redirect(url_for('register'))
        user = User(email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        flash('Registro exitoso. Inicia sesión.')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('index'))
        else:
            flash('Credenciales inválidas.')
            return redirect(url_for('login'))
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/post', methods=['POST'])
@login_required
def post_message():
    text = request.form['text']
    if not text or len(text) > 500:
        flash('Mensaje vacío o demasiado largo.')
        return redirect(url_for('index'))
    msg = Message(user_id=current_user.id, text=text)
    db.session.add(msg)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/edit/<int:msg_id>', methods=['POST'])
@login_required
def edit_message(msg_id):
    msg = Message.query.get_or_404(msg_id)
    if msg.user_id != current_user.id:
        flash('No puedes editar este mensaje.')
        return redirect(url_for('index'))
    text = request.form['text']
    if not text or len(text) > 500:
        flash('Mensaje vacío o demasiado largo.')
        return redirect(url_for('index'))
    msg.text = text
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/delete/<int:msg_id>', methods=['POST'])
@login_required
def delete_message(msg_id):
    msg = Message.query.get_or_404(msg_id)
    if msg.user_id != current_user.id:
        flash('No puedes borrar este mensaje.')
        return redirect(url_for('index'))
    db.session.delete(msg)
    db.session.commit()
    return redirect(url_for('index'))

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

if __name__ == '__main__':
    with app.app_context():
        if not os.path.exists('foro.db'):
            db.create_all()
    app.run(debug=True)
