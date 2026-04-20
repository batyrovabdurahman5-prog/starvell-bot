# StarvellBot — Telegram бот

## Установка

1. Установи Python 3.11+
2. `pip install -r requirements.txt`
3. Создай бота через @BotFather, получи токен
4. Включи Stars: @BotFather → /mybots → твой бот → Payments → Telegram Stars
5. Замени `YOUR_BOT_TOKEN` в bot.py или задай переменную окружения:
   ```
   set BOT_TOKEN=твой_токен
   python bot.py
   ```

## Деплой на Railway.app (бесплатно)

1. Зарегистрируйся на railway.app
2. New Project → Deploy from GitHub
3. Добавь переменную `BOT_TOKEN` в Settings → Variables
4. Готово — бот работает 24/7

## Цена

Измени `STARS_PRICE = 50` в bot.py на нужное количество Stars.
50 Stars ≈ 65 рублей по текущему курсу.
