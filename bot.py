
import os
import json
import logging
from telegram import Bot
from telegram.ext import Application, ContextTypes

TOKEN = os.environ["BOT_TOKEN"]
CANAL = "@reidoslinks7"

# COLOQUE SUAS MENSAGENS AQUI
PUBLICACOES = [
    {
        "video": "video1.mp4",
        "mensagem": "🔥 NÃO PERCA ESSA OPORTUNIDADE DE ENTRAR NO MAIOR GRUPO DE NOVINHAS VAZADAS!




🚀 Conteúdos exclusivos.
⭐️ Acesso a videos selecionados.
🔞 Mais de 2000 mídias 
🔐 Liberação após a confirmação do pagamento.


@obskurosnovinhas_bot"
    },
    {
        "video": "video2.mp4",
        "mensagem": "🔥 VIP OMEGLE


💎 Acesso a conteúdos exclusivos
⚡️ Pagamento rápido e automático
🔐 Acesso liberado após a confirmação
📲 Atendimento 24 horas

@reidoomeglevip_bot"
    },
    {
        "video": "video3.mp4",
        "mensagem": "🔞MEGA PACK BAIXA RENDA 


🔱CONTEUDOS DE BAIXA RENDA JAMAIS VISTO NA NET


🎁CAIU NA NET
🎁 DANÇANDO FUNK
🎁VAZADOS RAROS

@putipobresvazadas_bot"
    }
]

ARQUIVO_ESTADO = "estado.json"


async def enviar(context: ContextTypes.DEFAULT_TYPE):
    estado = 0

    if os.path.exists(ARQUIVO_ESTADO):
        with open(ARQUIVO_ESTADO, "r") as f:
            estado = json.load(f)

    item = PUBLICACOES[estado]

    try:
        with open(item["video"], "rb") as video:
            msg = await context.bot.send_video(
                chat_id=CANAL,
                video=video,
                caption=item["mensagem"]
            )

        context.job_queue.run_once(
            apagar,
            when=3600,
            data=(msg.chat_id, msg.message_id)
        )

        estado = (estado + 1) % len(PUBLICACOES)

        with open(ARQUIVO_ESTADO, "w") as f:
            json.dump(estado, f)

        logging.info("Vídeo enviado com sucesso!")

    except Exception:
        logging.exception("Erro ao enviar vídeo")


async def apagar(context: ContextTypes.DEFAULT_TYPE):
    chat_id, message_id = context.job.data

    try:
        await context.bot.delete_message(
            chat_id=chat_id,
            message_id=message_id
        )
    except Exception:
        logging.exception("Erro ao apagar vídeo")


async def iniciar(app: Application):
    app.job_queue.run_repeating(
        enviar,
        interval=300,
        first=1
    )


app = Application.builder().token(TOKEN).post_init(iniciar).build()

print("Bot iniciado!")
app.run_polling()
