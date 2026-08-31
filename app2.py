import os
from datetime import datetime
from flask import Flask, render_template, request

app2 = Flask(__name__)
app2.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key-change-this")

# 1. 便利な構文：コンテキストプロセッサ（すべてのテンプレートで共通の変数を使えるようにする）
@app2.context_processor
def inject_global_vars():
    return {
        'site_name': 'サッカーマネージャーポータル',
        'current_year': datetime.now().year
    }

# 2. 便利な構文：カスタムフィルター（テンプレート内で文字を装飾する）
@app2.template_filter('badge')
def badge_filter(text):
    return f"【公式認定】 {text}"

# 3. 便利な構文：リクエストフック（アクセス時の事前処理）
@app2.before_request
def before_request_func():
    # アクセス元のIPなどを取得できる便利な構文
    pass

@app2.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app2.run(debug=True, port=5001)
