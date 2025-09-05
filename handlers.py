from aiogram import types, F
from aiogram.filters.command import Command
from database import get_quiz_index, update_quiz_index, save_quiz_result, get_user_stats, get_leaderboard, get_total_players
from keyboards import generate_options_keyboard, get_start_keyboard, get_stats_keyboard
from quiz_data import quiz_data

# Добавляем счетчик правильных ответов
user_scores = {}

async def cmd_start(message: types.Message):
    await message.answer("Добро пожаловать в квиз по Python! 🐍", 
                        reply_markup=get_start_keyboard())

async def right_answer(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    
    # Увеличиваем счетчик правильных ответов
    user_scores[user_id] = user_scores.get(user_id, 0) + 1
    
    await callback.bot.edit_message_reply_markup(
        chat_id=user_id,
        message_id=callback.message.message_id,
        reply_markup=None
    )
    
    await callback.message.answer("✅ Верно!")
    current_question_index = await get_quiz_index(user_id)
    current_question_index += 1
    await update_quiz_index(user_id, current_question_index)
    
    if current_question_index < len(quiz_data):
        await get_question(callback.message, user_id)
    else:
        await finish_quiz(callback.message, user_id)

async def wrong_answer(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    
    await callback.bot.edit_message_reply_markup(
        chat_id=user_id,
        message_id=callback.message.message_id,
        reply_markup=None
    )
    
    current_question_index = await get_quiz_index(user_id)
    correct_option = quiz_data[current_question_index].correct_option
    
    await callback.message.answer(f"❌ Неправильно. Правильный ответ: {quiz_data[current_question_index].options[correct_option]}")
    
    current_question_index += 1
    await update_quiz_index(user_id, current_question_index)
    
    if current_question_index < len(quiz_data):
        await get_question(callback.message, user_id)
    else:
        await finish_quiz(callback.message, user_id)

async def finish_quiz(message: types.Message, user_id: int):
    score = user_scores.get(user_id, 0)
    total_questions = len(quiz_data)
    
    # Сохраняем результат
    username = message.from_user.username or message.from_user.first_name
    await save_quiz_result(user_id, username, score, total_questions)
    
    # Формируем сообщение с результатом
    percentage = (score / total_questions) * 100
    emoji = "🎉" if percentage >= 80 else "👍" if percentage >= 60 else "😊"
    
    result_message = (
        f"{emoji} Квиз завершен!\n\n"
        f"📊 Ваш результат: {score}/{total_questions}\n"
        f"📈 Процент правильных ответов: {percentage:.1f}%\n\n"
        f"💡 Хотите посмотреть статистику или таблицу лидеров?"
    )
    
    await message.answer(result_message, reply_markup=get_stats_keyboard())
    
    # Очищаем счетчик
    user_scores.pop(user_id, None)

async def get_question(message, user_id):
    current_question_index = await get_quiz_index(user_id)
    question_data = quiz_data[current_question_index]
    kb = generate_options_keyboard(question_data.options, question_data.options[question_data.correct_option])
    
    # Показываем прогресс
    progress = f"Вопрос {current_question_index + 1}/{len(quiz_data)}"
    await message.answer(f"📋 {progress}\n\n{question_data.question}", reply_markup=kb)

async def new_quiz(message: types.Message):
    user_id = message.from_user.id
    # Сбрасываем счетчик при начале нового квиза
    user_scores[user_id] = 0
    await update_quiz_index(user_id, 0)
    await get_question(message, user_id)

async def cmd_quiz(message: types.Message):
    await message.answer("🎯 Давайте начнем квиз!")
    await new_quiz(message)

async def cmd_stats(message: types.Message):
    user_id = message.from_user.id
    stats = await get_user_stats(user_id)
    
    if stats:
        score, total_questions, completion_date = stats
        percentage = (score / total_questions) * 100
        
        stats_message = (
            f"📊 Ваша статистика:\n\n"
            f"✅ Последний результат: {score}/{total_questions}\n"
            f"📈 Процент правильных: {percentage:.1f}%\n"
            f"📅 Дата прохождения: {completion_date}\n\n"
            f"Хотите посмотреть таблицу лидеров?"
        )
    else:
        stats_message = "📊 Вы еще не проходили квиз. Начните игру чтобы увидеть свою статистику!"
    
    await message.answer(stats_message, reply_markup=get_stats_keyboard())

async def cmd_leaderboard(message: types.Message):
    leaderboard = await get_leaderboard()
    total_players = await get_total_players()
    
    if leaderboard:
        leaderboard_text = "🏆 Топ-10 игроков:\n\n"
        
        for i, (username, score, total_questions, date) in enumerate(leaderboard, 1):
            percentage = (score / total_questions) * 100
            leaderboard_text += f"{i}. {username}: {score}/{total_questions} ({percentage:.1f}%)\n"
        
        leaderboard_text += f"\n👥 Всего игроков: {total_players}"
    else:
        leaderboard_text = "🏆 Пока нет результатов. Будьте первым!"
    
    await message.answer(leaderboard_text)

async def cmd_help(message: types.Message):
    help_text = (
        "🤖 Команды бота:\n\n"
        "/start - Начать работу с ботом\n"
        "/quiz - Начать квиз\n"
        "/stats - Посмотреть свою статистику\n"
        "/leaderboard - Таблица лидеров\n"
        "/help - Помощь\n\n"
        "🎯 Проходите квиз и улучшайте свои знания Python!"
    )
    await message.answer(help_text)