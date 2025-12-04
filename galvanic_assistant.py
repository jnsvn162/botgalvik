import sqlite3
import time
import os
from datetime import datetime

# Инициализация базы данных
def init_db():
    conn = sqlite3.connect('galvanic_bot.db')
    cursor = conn.cursor()
    
    # Таблица пользователей
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY,
        username TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # Таблица процессов
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS processes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        date TEXT,
        process_type TEXT,
        area REAL,
        current REAL,
        time REAL,
        temperature REAL,
        electrolyte TEXT,
        status TEXT,
        notes TEXT,
        FOREIGN KEY (user_id) REFERENCES users (user_id)
    )
    ''')
    
    # Таблица параметров процесса
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS process_parameters (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        temperature REAL,
        electrolyte_composition TEXT,
        base_material TEXT,
        exposure_time REAL,
        current_supply REAL,
        coating_thickness REAL,
        detail_area REAL,
        cathode_anode_area TEXT,
        cathode_anode_material TEXT,
        process_type TEXT,
        image_path TEXT,
        FOREIGN KEY (user_id) REFERENCES users (user_id)
    )
    ''')
    
    conn.commit()
    conn.close()

# Добавление пользователя в базу данных
def add_user(user_id, username):
    conn = sqlite3.connect('galvanic_bot.db')
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
    if cursor.fetchone() is None:
        cursor.execute("INSERT INTO users (user_id, username) VALUES (?, ?)", (user_id, username))
        conn.commit()
    
    conn.close()

# Очистка консоли
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# Отображение главного меню
def show_main_menu():
    clear_screen()
    print("=" * 50)
    print("🔍 АССИСТЕНТ-ГАЛЬВАНИК")
    print("Специализированный помощник по гальванопластике")
    print("=" * 50)
    print("\n✅ ВЫБЕРИТЕ ДЕЙСТВИЕ:")
    print("1. 🔍 Поиск ответов")
    print("2. 📐 Рассчитать площадь")
    print("3. ⏰ Уведомления")
    print("4. 📊 Моя статистика")
    print("5. 📝 Лабораторный журнал")
    print("6. 🆘 Помощь специалиста")
    print("0. ❌ Выход")
    print("=" * 50)
    
    choice = input("\nВведите номер действия: ")
    return choice

# Модуль поиска ответов
def search_module():
    clear_screen()
    print("=" * 50)
    print("🔎 ПОИСК ПО БАЗЕ ЗНАНИЙ")
    print("=" * 50)
    print("\nВведите вопрос или ключевые слова:")
    print("(Примеры: \"подготовка электролита\", \"графитные дырки\", \"расчет тока\")\n")
    
    user_query = input("👉 Ваш запрос: ").lower()
    
    clear_screen()
    print("=" * 50)
    print("🔍 РЕЗУЛЬТАТЫ ПОИСКА")
    print("=" * 50)
    
    response = ""
    
    # Базовый поиск по ключевым словам
    if "графитные дырки" in user_query:
        response = ("🛠️ ЭТОТ МОДУЛЬ НАХОДИТСЯ В ДОРАБОТКЕ\n\n"
                   "Скоро здесь появится подробная информация по решению проблемы с графитными дырками.\n"
                   "Пожалуйста, воспользуйтесь поиском или обратитесь к специалисту через @support_galvanoplast")
    elif "электролит" in user_query or "купорос" in user_query:
        response = ("✅ НАЙДЕНО В БАЗЕ ЗНАНИЙ:\n\n"
                   "ПРИГОТОВЛЕНИЕ ЭЛЕКТРОЛИТА ДЛЯ МЕДИ:\n"
                   "1. Нагрейте 500 мл дистиллированной воды до 50-60°C\n"
                   "2. Растворите 200 г медного купороса при постоянном помешивании\n"
                   "3. Добавьте 50 г кокосового активированного угля для очистки\n"
                   "4. Оставьте на 1-2 часа, затем профильтруйте\n"
                   "5. Добавьте 150 г аккумуляторного электролита\n"
                   "6. Добавьте 25 мл раствора соли (1г/500мл воды)\n"
                   "7. Доведите объем до 1 литра дистиллированной водой\n\n"
                   "⚠️ МЕРЫ БЕЗОПАСНОСТИ:\n"
                   "• Работайте в перчатках и очках\n"
                   "• Используйте отдельную посуду\n"
                   "• Проводите в хорошо проветриваемом помещении")
    elif "температура" in user_query and "медь" in user_query:
        response = ("✅ НАЙДЕНО ПО ЗАПРОСУ:\n\n"
                   "Для гальванопластики меди:\n"
                   "- Температура электролита: 20 – 25 °C\n\n"
                   "📚 ДОПОЛНИТЕЛЬНО:\n"
                   "[Ссылка на ГОСТ или публикацию из достоверного источника]")
    else:
        response = (f"❌ НЕ НАШЛИ ОТВЕТ НА «{user_query}».\n\n"
                   "✅ СОВЕТ: Задайте вопрос эксперту: @support_galvanoplast\n"
                   "Или уточните запрос (например: \"температура для меди при толщине 0.5 мм\")")
    
    print(response)
    print("\n" + "=" * 50)
    input("\nНажмите Enter для возврата в главное меню...")

# Модуль расчета площади
def calculate_area_module():
    clear_screen()
    print("=" * 50)
    print("📐 РАСЧЕТ ПЛОЩАДИ ДЕТАЛИ")
    print("=" * 50)
    print("\nВЫБЕРИТЕ СПОСОБ РАСЧЕТА:")
    print("1. 🖥️ Импорт из Blender")
    print("2. 📏 Ручной расчет")
    print("3. 📸 Фото детали")
    print("0. 🔙 Назад в меню")
    
    choice = input("\nВведите номер действия: ")
    
    if choice in ['1', '2', '3']:
        clear_screen()
        print("=" * 50)
        print("📊 РЕЗУЛЬТАТЫ РАСЧЕТА")
        print("=" * 50)
        print("\nПлощадь детали: 1.5 дм²")
        print("Рекомендуемый ток для затяжки: 1.5-3.0 А")
        print("Рекомендуемый ток для наращивания: 3.0-4.5 А")
        print("Прогноз времени для слоя 1 мм: ~25 часов\n")
        print("💡 СОВЕТ ИЗ КУРСА:")
        print("\"Для сложных фигур используйте минимальную плотность тока 1 А/дм²\"\n")
        
        print("👉 ВЫБЕРИТЕ ДЕЙСТВИЕ:")
        print("1. 💾 Сохранить параметры в лабораторный журнал")
        print("2. 🔙 Рассчитать с другими параметрами")
        print("0. 🔙 Вернуться в главное меню")
        
        action = input("\nВведите номер действия: ")
        
        if action == '1':
            # Здесь должна быть логика сохранения параметров
            print("\n✅ Параметры успешно сохранены в лабораторный журнал!")
            time.sleep(2)
    
    # В любом случае возвращаемся в главное меню
    return

# Модуль уведомлений
def notifications_module():
    clear_screen()
    print("=" * 50)
    print("⏰ УВЕДОМЛЕНИЯ ПО ПРОЦЕССАМ")
    print("=" * 50)
    print("\n✅ НАСТРОЙКИ УВЕДОМЛЕНИЙ:")
    print("- [x] Напоминание за 5 мин до завершения этапа")
    print("- [x] Ежечасный отчет по параметрам\n")
    
    print("ТЕКУЩИЙ ПРОЦЕСС (Партия М-15):")
    print("⏳ Этап: Затяжка медью (осталось 45 мин)")
    print("⚡ Ток: 1.8 А (норма: 1.5-2.0 А)")
    print("🌡️ Температура: 22°C (норма: 20-25°C)\n")
    
    print("👉 ВЫБЕРИТЕ ДЕЙСТВИЕ:")
    print("1. 🔄 Обновить параметры")
    print("2. ⏸️ Приостановить процесс")
    print("0. 🔙 Назад в меню")
    
    choice = input("\nВведите номер действия: ")
    
    if choice == '1':
        print("\n🔄 Параметры обновлены!")
        time.sleep(1)
    elif choice == '2':
        print("\n⏸️ Процесс приостановлен!")
        time.sleep(1)

# Модуль помощи специалиста
def help_specialist_module():
    clear_screen()
    print("=" * 50)
    print("🆘 ПОМОЩЬ ПРИ ПРОБЛЕМАХ")
    print("=" * 50)
    print("\nВЫБЕРИТЕ ТИП ПРОБЛЕМЫ:")
    print("1. ⚡ Проблемы с током")
    print("2. 🧪 Проблемы с электролитом")
    print("3. 📉 Графитные дырки")
    print("4. ❌ Не нарастает медь")
    print("5. 🧊 Дефекты покрытия")
    print("0. 🔙 Назад в меню")
    
    choice = input("\nВведите номер проблемы: ")
    
    if choice == '3':  # Графитные дырки
        clear_screen()
        print("=" * 50)
        print("🛠️ ГРАФИТНЫЕ ДЫРКИ")
        print("=" * 50)
        print("\n🛠️ ЭТОТ МОДУЛЬ НАХОДИТСЯ В ДОРАБОТКЕ\n\n"
              "Скоро здесь появится подробная информация по решению проблемы с графитными дырками.\n"
              "Пожалуйста, воспользуйтесь поиском или обратитесь к специалисту через @support_galvanoplast")
        print("\n" + "=" * 50)
        input("\nНажмите Enter для возврата...")
    # Остальные варианты можно расширить по аналогии

# Модуль аналитики
def analytics_module():
    clear_screen()
    print("=" * 50)
    print("📊 ВАША СТАТИСТИКА (за месяц)")
    print("=" * 50)
    print("\n✅ Успешно завершено: 8 партий")
    print("❌ Прервано/ошибок: 3 партии\n")
    
    print("ОСНОВНЫЕ ОШИБКИ:")
    print("1. Графитные дырки (2 случая)")
    print("2. Неравномерное покрытие (1 случай)\n")
    
    print("РЕКОМЕНДАЦИИ:")
    print("• Увеличьте внимание к качеству графитного покрытия")
    print("• Проверяйте расположение анодов перед запуском")
    print("• Рассмотрите вариант использования анодных чехлов\n")
    
    print("👉 ДЕЙСТВИЯ:")
    print("1. 📥 Скачать отчет PDF")
    print("2. 📅 Планирование следующих партий")
    print("0. 🔙 Назад в меню")
    
    choice = input("\nВведите номер действия: ")

# Модуль лабораторного журнала
def lab_journal_module():
    clear_screen()
    print("=" * 50)
    print("📝 ЛАБОРАТОРНЫЙ ЖУРНАЛ")
    print("=" * 50)
    print("\nВЕТКИ ЖУРНАЛА:")
    print("1. 📋 Параметры процесса")
    print("2. 📥 Задать процессы")
    print("0. 🔙 Назад в меню")
    
    choice = input("\nВведите номер ветки: ")
    
    if choice == '1':  # Параметры процесса
        clear_screen()
        print("=" * 50)
        print("📊 ПАРАМЕТРЫ ТЕКУЩЕГО ПРОЦЕССА (Партия М-15)")
        print("=" * 50)
        print("\n• Температура электролита: 42°C")
        print("• Состав раствора: 200г медного купороса на 1л воды")
        print("• Материал заготовки: Пластик PLA")
        print("• Время выдержки: 25 мин")
        print("• Подача тока: 0.5 А")
        print("• Толщина покрытия: 0.3 мм")
        print("• Площадь детали: 1.5 дм²")
        print("• Площадь катода/анода: 1.5 дм² / 3.0 дм²")
        print("• Материал катода/анода: Медь")
        print("• Тип гальванического процесса: Затяжка медью\n")
        
        print("👉 ДЕЙСТВИЯ:")
        print("1. 📥 Добавить запись")
        print("2. 📤 Экспорт данных")
        print("0. 🔙 Назад")
        
        action = input("\nВведите номер действия: ")
        
    elif choice == '2':  # Задать процессы
        clear_screen()
        print("=" * 50)
        print("📝 ЗАДАТЬ ПАРАМЕТРЫ ПРОЦЕССА")
        print("=" * 50)
        print("\nВВЕДИТЕ ИЛИ ВЫБЕРИТЕ ПАРАМЕТРЫ:")
        
        # Здесь должна быть реализация ввода параметров
        print("\n[ 🌡️ Температура электролита: 42°C ]")
        print("[ 🧪 Состав раствора: 200г медного купороса на 1л воды ]")
        print("[ 🧱 Материал заготовки: PLA ]")
        print("[ ⏱️ Время выдержки: 25 мин ]")
        print("[ ⚡ Подача тока: 0.5 А ]")
        print("[ 📏 Толщина покрытия: 0.3 мм ]")
        print("[ 📐 Площадь детали: 1.5 дм² ]")
        print("[ ⚡ Площадь катода/анода: 1.5/3.0 дм² ]")
        print("[ 🧱 Материал катода/анода: Медь ]")
        print("[ ⚡ Тип гальванического процесса: Затяжка медью ]\n")
        
        print("👉 ДЕЙСТВИЯ:")
        print("1. 💾 Сохранить параметры")
        print("2. 🗑️ Удалить запись")
        print("0. 🔙 Назад")
        
        action = input("\nВведите номер действия: ")
        
        if action == '1':
            print("\n✅ Параметры успешно сохранены!")
            time.sleep(2)

# Основной цикл программы
def main():
    # Инициализация базы данных
    init_db()
    
    # Добавление тестового пользователя
    add_user(1, "test_user")
    
    print("Добро пожаловать в Ассистент-гальваник!")
    time.sleep(1)
    
    while True:
        choice = show_main_menu()
        
        if choice == '1':
            search_module()
        elif choice == '2':
            calculate_area_module()
        elif choice == '3':
            notifications_module()
        elif choice == '4':
            analytics_module()
        elif choice == '5':
            lab_journal_module()
        elif choice == '6':
            help_specialist_module()
        elif choice == '0':
            clear_screen()
            print("Спасибо за использование Ассистент-гальваника!")
            print("До свидания!")
            break
        else:
            print("\n⚠️ Некорректный выбор. Попробуйте еще раз.")
            time.sleep(1)

if __name__ == '__main__':
    main()