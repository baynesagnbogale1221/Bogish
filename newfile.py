
import os
import glob
import yt_dlp
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

def download_music(query):
    # የድሮ ፋይሎችን ማጥዳት
    for f in glob.glob("music.*"):
        try: os.remove(f)
        except: pass

    ydl_opts = {
        'format': 'bestaudio/best',
        'default_search': 'ytsearch1:', # ወደ ዩቲዩብ ተመልሰናል
        'outtmpl': 'music.%(ext)s',
        'noplaylist': True,
        # ዩቲዩብ እንዳይከለክለን ስልክ እንመስላለን (User-Agent)
        'user_agent': 'Mozilla/5.0 (Android 13; Mobile; rv:109.0) Gecko/114.0 Firefox/114.0',
        'quiet': True
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([query])
    
    files = glob.glob("music.*")
    return files[0] if files else None

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    await update.message.reply_text(f"ሙዚቃውን ከ YouTube ላይ በጥራት እየፈለግኩ ነው: {user_text}...")
    
    try:
        file_path = download_music(user_text)
        if file_path:
            with open(file_path, 'rb') as audio:
                # 'performer' እና 'title' መጨመር ለሙዚቃው ውበት ይሰጠዋል
                await update.message.reply_audio(
                    audio=audio, 
                    title=user_text,
                    performer="My Boge Bot"
                )
            os.remove(file_path)
        else:
            await update.message.reply_text("ይቅርታ፣ ዘፈኑን ማግኘት አልቻልኩም።")
    except Exception as e:
        await update.message.reply_text(f"ስህተት: {e}")

if __name__ == '__main__':
    TOKEN = "7514525305:AAEO4nMx2w5CPstVvNJS3gbCIWHT8OWKIOM"
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    print("ቦቱ በዩቲዩብ ዘዴ ተጀምሯል...")
    app.run_polling()





