import os
from typing import Final
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, CallbackQueryHandler

import random


TOKEN: Final = '9178256613:AAFW8_KLsQzoZINbZaIqG54WsZJwF74Fc5k'
BOT_USERNAME: Final = '@SoFreshTestBot'

# Commands

async def joke_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Why do programmers prefer dark mode? Light attracts bugs.')

async def dice_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name: str = update.effective_user.first_name
    sides: int = 6
    if context.args:
        try:
            sides = int(context.args[0])
        except ValueError:
            await update.message.reply_text('Not a number! Hint /dice 20')
            return

    if sides < 2:
        await update.message.reply_text('Dice needs at least 2 sides.')
        return
    
    number: int = random.randint(1,sides)
    await update.message.reply_text(f'{name}, you rolled {number}')




# button

keyboard = InlineKeyboardMarkup([[InlineKeyboardButton('flip again', callback_data='flip')]])


async def flip_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    side: str = random.choice(['heads', 'tails'])
    await update.message.reply_text(side, reply_markup= keyboard)


async def button_press(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()  # tells Telegram "got the press"
    side: str = random.choice(['Heads', 'Tails'])
    await query.message.reply_text(side, reply_markup=keyboard)



app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler('joke', joke_command))

app.add_handler(CommandHandler('dice', dice_command))

app.add_handler(CommandHandler('flip', flip_command))
app.add_handler(CallbackQueryHandler(button_press))

print('Bot is running...')
app.run_polling()