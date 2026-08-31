import os
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
# 秘密鍵の設定（Google OAuthの記述はすべて削除済み）
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key-change-this")

# ダミーのユーザー保存用（本番環境ではデータベースをご利用ください）
users_db = {}

# --- ホーム画面 ---
@app.route('/')
def index():
    return render_template('index.html')

# --- ユーザー登録画面 ---
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # import した request を使ってフォームの値を取得
        username = request.form.get('username')
        password = request.form.get('password')
        
        if not username or not password:
            flash('ユーザー名とパスワードを入力してください。', 'danger')
            return redirect(url_for('register'))
            
        if username in users_db:
            flash('すでに使用されているユーザー名です。', 'danger')
            return redirect(url_for('register'))
            
        # パスワードを安全にハッシュ化
        users_db[username] = generate_password_hash(password)
        flash('登録が完了しました。ログインしてください。', 'success')
        return redirect(url_for('login'))
        
    return render_template('register.html')

# --- ログイン画面 ---
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        hashed_pw = users_db.get(username)
        if hashed_pw and check_password_hash(hashed_pw, password):
            session['user'] = username
            # ログイン出来ましたを表示
            flash('ログイン出来ました！', 'success')
            return redirect(url_for('scoreboard'))
        else:
            flash('ユーザー名またはパスワードが間違っています。', 'danger')
            
    return render_template('login.html')

# --- ログアウト ---
@app.route('/logout')
def logout():
    session.pop('user', None)
    flash('ログアウトしました。', 'info')
    return redirect(url_for('index'))

# --- スコアボード（※ログインが必須） ---
@app.route('/scoreboard')
def scoreboard():
    # ログインしていない場合はログイン画面へ飛ばす
    if 'user' not in session:
        flash('スコアボードを利用するにはログインが必要です。', 'warning')
        return redirect(url_for('login'))
        
    return render_template('scoreboard.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
