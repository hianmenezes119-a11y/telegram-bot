
import os
import json
import time
import requests

TOKEN = os.environ["BOT_TOKEN"]
CANAL = "@reidoslinks7"

# EDITE SUAS MENSAGENS AQUI
VIDEOS = [
    {
        "arquivo": "video 1.mp4",
        "mensagem": "🔥 NÃO PERCA ESSA OPORTUNIDADE DE ENTRAR NO MAIOR GRUPO DE NOVINHAS VAZADAS!




🚀 Conteúdos exclusivos.
⭐️ Acesso a videos selecionados.
🔞 Mais de 2000 mídias 
🔐 Liberação após a confirmação do pagamento.


@obskurosnovinhas_bot"
    },
    {
        "arquivo": "video2.mp4",
        "mensagem": "🔥 VIP OMEGLE


💎 Acesso a conteúdos exclusivos
⚡️ Pagamento rápido e automático
🔐 Acesso liberado após a confirmação
📲 Atendimento 24 horas

@reidoomeglevip_bot"
    },
    {
        "arquivo": "video3.mp4",
        "mensagem": "🔞MEGA PACK BAIXA RENDA 


🔱CONTEUDOS DE BAIXA RENDA JAMAIS VISTO NA NET


🎁CAIU NA NET
🎁 DANÇANDO FUNK
🎁VAZADOS RAROS

@putipobresvazadas_bot"
    }
]

ESTADO = "estado.json"
BASE = f"https://api.telegram.org/bot{TOKEN}"


def carregar_estado():
    if os.path.exists(ESTADO):
        with open(ESTADO, "r", encoding="utf-8") as f:
            return json.load(f)

    return {"indice": 0, "pendentes": []}


def salvar_estado(estado):
    with open(ESTADO, "w", encoding="utf-8") as f:
        json.dump(estado, f, ensure_ascii=False, indent=2)


def apagar_vencidos(estado):
    agora = time.time()
    restantes = []

    for item in estado["pendentes"]:
        if item["apagar_em"] <= agora:
            resposta = requests.post(
                f"{BASE}/deleteMessage",
                data={
                    "chat_id": CANAL,
                    "message_id": item["message_id"]
                },
                timeout=30
            )

            if not resposta.ok:
                print("Erro ao apagar:", resposta.text)
        else:
            restantes.append(item)

    estado["pendentes"] = restantes


def enviar_video(estado):
    item = VIDEOS[estado["indice"]]
    
    with open(item["arquivo"], "rb") as arquivo:
        resposta = requests.post(
            f"{BASE}/sendVideo",
            data={
                "chat_id": CANAL,
                "caption": item["mensagem"]
            },
            files={"video": arquivo},
            timeout=180
        )

    dados = resposta.json()

    if not dados.get("ok"):
        raise Exception(f"Erro no Telegram: {dados}")

    mensagem = dados["result"]

    estado["pendentes"].append({
        "message_id": mensagem["message_id"],
        "apagar_em": time.time() + 3600
    })

    estado["indice"] = (estado["indice"] + 1) % len(VIDEOS)


def main():
    estado = carregar_estado()

    # Primeiro apaga os vídeos que completaram uma hora.
    apagar_vencidos(estado)

    # Depois envia o próximo vídeo.
    enviar_video(estado)

    salvar_estado(estado)
    print("Execução concluída!")


if __name__ == "__main__":
    main()
