from flask import Flask, request
import sqlite3
from query_shield import QueryShield

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('lab.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    return "Query Lab запущен! Перейди по /vuln?id=1 для теста."

@app.route('/vuln')
def vuln():
    user_id = request.args.get('id', '')
    
    if QueryShield.detect_sqli(user_id):
        return "Обнаружена попытка SQL-инъекции!", 403
    
    conn = get_db_connection()
    # Безопасный вызов через вопросительный знак (предотвращает ошибки синтаксиса)
    user = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    conn.close()
    
    return str(dict(user)) if user else "Пользователь не найден"

if __name__ == '__main__':
    app.run(debug=True)