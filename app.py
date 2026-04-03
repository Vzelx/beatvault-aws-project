from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_session import Session
from config import Config
from models.db import get_connection, init_db
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import boto3
import redis
import uuid
import os

app = Flask(__name__)
app.config.from_object(Config)

# Setup Redis/Valkey for sessions
r = redis.Redis(
    host=Config.REDIS_HOST,
    port=Config.REDIS_PORT,
    decode_responses=False
)
app.config['SESSION_REDIS'] = r
Session(app)

# S3 client
s3 = boto3.client('s3', region_name=Config.AWS_REGION)

# ─── Auth Routes ────────────────────────────────────────────

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        password_hash = generate_password_hash(password)
        
        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    'INSERT INTO users (username, email, password_hash) VALUES (%s, %s, %s)',
                    (username, email, password_hash)
                )
            conn.commit()
            flash('Account created. Please log in.', 'success')
            return redirect(url_for('login'))
        except Exception as e:
            flash('Username or email already exists.', 'danger')
        finally:
            conn.close()
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    'SELECT * FROM users WHERE username = %s', (username,)
                )
                user = cursor.fetchone()
        finally:
            conn.close()
        
        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            return redirect(url_for('index'))
        else:
            flash('Invalid credentials.', 'danger')
    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


# ─── Main Routes ─────────────────────────────────────────────

@app.route('/')
def index():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute('''
                SELECT t.*, u.username as uploader 
                FROM tracks t 
                JOIN users u ON t.uploaded_by = u.id
                ORDER BY t.created_at DESC
            ''')
            tracks = cursor.fetchall()
    finally:
        conn.close()
    
    return render_template('index.html', tracks=tracks, username=session['username'])


@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        title = request.form['title']
        artist = request.form['artist']
        file = request.files['track']
        
        if file:
            filename = secure_filename(file.filename)
            s3_key = f"tracks/{uuid.uuid4()}-{filename}"
            
            # Upload to S3
            s3.upload_fileobj(
                file,
                Config.S3_BUCKET,
                s3_key,
                ExtraArgs={'ContentType': file.content_type}
            )
            
            # Save metadata to RDS
            conn = get_connection()
            try:
                with conn.cursor() as cursor:
                    cursor.execute(
                        'INSERT INTO tracks (title, artist, s3_key, uploaded_by) VALUES (%s, %s, %s, %s)',
                        (title, artist, s3_key, session['user_id'])
                    )
                conn.commit()
                flash('Track uploaded successfully.', 'success')
                return redirect(url_for('index'))
            finally:
                conn.close()
    
    return render_template('upload.html')


@app.route('/play/<int:track_id>')
def play(track_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute('SELECT * FROM tracks WHERE id = %s', (track_id,))
            track = cursor.fetchone()
    finally:
        conn.close()
    
    if not track:
        flash('Track not found.', 'danger')
        return redirect(url_for('index'))
    
    # Generate presigned URL (valid for 1 hour)
    url = s3.generate_presigned_url(
        'get_object',
        Params={'Bucket': Config.S3_BUCKET, 'Key': track['s3_key']},
        ExpiresIn=3600
    )
    
    return render_template('index.html',
                           tracks=get_all_tracks(),
                           play_url=url,
                           playing=track,
                           username=session['username'])


def get_all_tracks():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute('''
                SELECT t.*, u.username as uploader 
                FROM tracks t 
                JOIN users u ON t.uploaded_by = u.id
                ORDER BY t.created_at DESC
            ''')
            return cursor.fetchall()
    finally:
        conn.close()


# ─── Init ────────────────────────────────────────────────────

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)