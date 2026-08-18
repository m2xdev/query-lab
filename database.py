import sqlite3

def init_db():
    # Создает файл базы данных lab.db
    conn = sqlite3.connect('lab.db')
    cursor = conn.cursor()
    
    # Создаем таблицу пользователей
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            role TEXT NOT NULL
        )
    ''')
    
    # Добавляем данные для тестов, если таблица пуста
    cursor.execute('SELECT COUNT(*) FROM users')
    if cursor.fetchone()[0] == 0:
        cursor.executemany('INSERT INTO users (username, role) VALUES (?, ?)', [
            ('admin', 'administrator'),
            ('alice', 'user'),
            ('bob', 'user')
        ])
        
    conn.commit()
    conn.close()

# Если запустить этот файл отдельно, он инициализирует БД
if __name__ == '__main__':
    init_db()
    print("База данных lab.db успешно создана!")