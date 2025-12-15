import TelegramBot from 'node-telegram-bot-api';
import dotenv from 'dotenv';

dotenv.config();

const token = process.env.TELEGRAM_TOKEN;

// Activar modo polling
const bot = new TelegramBot(token, { polling: true });

// /start
bot.onText(/\/start/, (msg) => {
  const chatId = msg.chat.id;
  bot.sendMessage(chatId, "¡Hola! Soy tu TelegramBot en JavaScript. ¿En qué puedo ayudarte?");
});

// /hola
bot.onText(/\/hola/, (msg) => {
  const chatId = msg.chat.id;
  bot.sendMessage(chatId, " ¡Hola! Bienvenido al bot ");
});

// /Como esta
bot.onText(/\/Como esta/, (msg) => {
  const chatId = msg.chat.id;
  bot.sendMessage(chatId, "Bien ¡Gracias por preguntar!  ");
});

// Responder cualquier texto
bot.on('message', (msg) => {
  const chatId = msg.chat.id;
  const text = msg.text;

  // Evitar responder a comandos
  if (text.startsWith('/')) return;

  bot.sendMessage(chatId, `Recibí tu mensaje: *${text}*`, { parse_mode: "Markdown" });
});

console.log(" Iniciando nuestro bot...");
