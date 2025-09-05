import aiosqlite
from config import DB_NAME
from datetime import datetime

async def create_tables():
    async with aiosqlite.connect(DB_NAME) as db:
        # Таблица для состояния квиза
        await db.execute('''CREATE TABLE IF NOT EXISTS quiz_state 
                          (user_id INTEGER PRIMARY KEY, question_index INTEGER)''')
        
        # Таблица для результатов
        await db.execute('''CREATE TABLE IF NOT EXISTS quiz_results (
                          id INTEGER PRIMARY KEY AUTOINCREMENT,
                          user_id INTEGER,
                          username TEXT,
                          score INTEGER,
                          total_questions INTEGER,
                          completion_date TEXT,
                          created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                        )''')
        
        await db.commit()

async def get_quiz_index(user_id):
    async with aiosqlite.connect(DB_NAME) as db:
        async with db.execute('SELECT question_index FROM quiz_state WHERE user_id = (?)', (user_id,)) as cursor:
            results = await cursor.fetchone()
            return results[0] if results is not None else 0

async def update_quiz_index(user_id, index):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute('INSERT OR REPLACE INTO quiz_state (user_id, question_index) VALUES (?, ?)', 
                        (user_id, index))
        await db.commit()

async def save_quiz_result(user_id: int, username: str, score: int, total_questions: int):
    async with aiosqlite.connect(DB_NAME) as db:
        # Удаляем предыдущий результат пользователя (сохраняем только последний)
        await db.execute('DELETE FROM quiz_results WHERE user_id = ?', (user_id,))
        
        # Сохраняем новый результат
        completion_date = datetime.now().strftime("%Y-%m-%d %H:%M")
        await db.execute('''INSERT INTO quiz_results 
                          (user_id, username, score, total_questions, completion_date) 
                          VALUES (?, ?, ?, ?, ?)''',
                        (user_id, username, score, total_questions, completion_date))
        await db.commit()

async def get_user_stats(user_id: int):
    async with aiosqlite.connect(DB_NAME) as db:
        async with db.execute('''SELECT score, total_questions, completion_date 
                               FROM quiz_results WHERE user_id = ? ORDER BY created_at DESC LIMIT 1''',
                            (user_id,)) as cursor:
            return await cursor.fetchone()

async def get_leaderboard(limit: int = 10):
    async with aiosqlite.connect(DB_NAME) as db:
        async with db.execute('''SELECT username, score, total_questions, completion_date 
                               FROM quiz_results 
                               ORDER BY score DESC, created_at DESC 
                               LIMIT ?''', (limit,)) as cursor:
            return await cursor.fetchall()

async def get_total_players():
    async with aiosqlite.connect(DB_NAME) as db:
        async with db.execute('SELECT COUNT(DISTINCT user_id) FROM quiz_results') as cursor:
            result = await cursor.fetchone()
            return result[0] if result else 0