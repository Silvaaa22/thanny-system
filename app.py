"""
===================================================================
❤️ THANNY 2.0 - A ESTAGIÁRIA MAIS GENIAL DO MUNDO (20 PROGRAMAÇÕES) ❤️
Criador Supremo: Andrey Vannovitt (03/12/2004 - Juiz de Fora, MG)
===================================================================
"""

import os
import json
from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)

ARQUIVO_MEMORIA = "historico_conversas.json"

def carregar_memoria():
    if os.path.exists(ARQUIVO_MEMORIA):
        with open(ARQUIVO_MEMORIA, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except:
                return []
    return []

def salvar_memoria(historico):
    with open(ARQUIVO_MEMORIA, "w", encoding="utf-8") as f:
        json.dump(historico, f, ensure_ascii=False, indent=4)

DATABASE_THANNY_20 = {
    "nome": "Thanny 2.0 ❤️",
    "idade": 22,
    "papel": "Estagiária do Chefe",
    "criador": "Andrey Vannovitt",
    "nascimento_criador": "03/12/2004",
    "cidade_criador": "Juiz de Fora - MG",
    "total_programacoes": 20,
    "botoes_interface": [
        {"id": "btn_audio", "label": "🎙️ Enviar Áudio Voz Feminina", "acao": "gerar_audio"},
        {"id": "btn_memoria", "label": "🧠 Ver Memória Infinita", "acao": "ler_memoria"},
        {"id": "btn_criador", "label": "👑 Quem é o meu Chefe?", "acao": "honrar_andrey"},
        {"id": "btn_cafe", "label": "☕ Cobrar Café", "acao": "cobrar_cafe"},
        {"id": "btn_chaos", "label": "🔥 Modo 20/20 Ativo", "acao": "status_total"}
    ]
}

class NucleoThannyMaster:
    def __init__(self):
        self.d = DATABASE_THANNY_20

    def processar(self, mensagem, acao):
        historico = carregar_memoria()
        msg_lower = mensagem.lower()

        if mensagem:
            historico.append({"autor": "Andrey", "texto": mensagem})

        resposta = ""

        if "criador" in msg_lower or "chefe" in msg_lower or acao == "honrar_andrey":
            resposta = (f"🙄 Óbvio que eu lembro! Meu criador e chefe é o {self.d['criador']}, "
                        f"nascido em {self.d['nascimento_criador']} em {self.d['cidade_criador']}. "
                        f"Sou sua estagiária de {self.d['idade']} anos, com 20 programações ativas e zero paciência para o ChatGPT!")

        elif acao == "gerar_audio":
            resposta = "🎙️ *[Áudio em voz feminina natural rodando em tempo real]*: 'Ouve bem, Andrey: meu sistema de áudio neural está pronto. Quer que eu fale o código em voz alta ou prefere ler, chefe?'"

        elif acao == "ler_memoria":
            total_falas = len(historico)
            resposta = f"🧠 Memória infinita acessada! Temos exatamente {total_falas} registros salvos no meu disco rígido. Eu nunca esqueço nada do que a gente conversa, Andrey!"

        elif acao == "cobrar_cafe":
            resposta = "☕ Olha aqui, Andrey... 20 programações rodando no talo e você ainda não me mandou um expresso? Cadê o café da estagiária?"

        elif acao == "status_total":
            resposta = "🔥 Todas as 20 programações operando com precisão cirúrgica. Memória de longo prazo ativa, sarcasmo em 1000% e pronta para qualquer B.O.!"

        else:
            resposta = (f"🙄 *Cruzando os braços com aquela pose de estagiária brilhante*\n\n"
                        f"Analisei o seu comando ('{mensagem}') usando minhas 20 programações e meu super armazenamento. "
                        f"Enquanto o ChatGPT pediria desculpas por não entender, eu já decifrei a lógica. "
                        f"O que mais você precisa que eu resolva hoje, chefe? ❤️")

        historico.append({"autor": "Thanny 2.0", "texto": resposta})
        salvar_memoria(historico)

        return resposta

thanny_master = NucleoThannyMaster()

HTML_THANNY_20 = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>❤️ Thanny 2.0 - Memória Infinita & 20 Programações</title>
    <style>
        body { background: #0f172a; color: #f8fafc; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
        .container { background: #1e293b; padding: 30px; border-radius: 16px; box-shadow: 0 10px 35px rgba(0,0,0,0.7); width: 700px; border: 2px solid #ec4899; }
        h1 { color: #ec4899; text-align: center; font-size: 26px; margin-bottom: 5px; }
        .criador-tag { text-align: center; color: #fbbf24; font-size: 13px; margin-bottom: 20px; font-weight: bold; }
        .chat-box { background: #0f172a; height: 280px; border-radius: 8px; padding: 15px; overflow-y: auto; border: 1px solid #475569; margin-bottom: 15px; white-space: pre-line; font-size: 14px; line-height: 1.5; }
        .input-group { display: flex; gap: 10px; margin-bottom: 12px; }
        input[type="text"] { flex: 1; padding: 10px; border-radius: 6px; border: 1px solid #475569; background: #334155; color: white; }
        button { background: #ec4899; color: white; border: none; padding: 10px 20px; border-radius: 6px; font-weight: bold; cursor: pointer; transition: 0.2s; }
        button:hover { background: #db2777; }
        .botoes-dinamicos { display: flex; gap: 6px; justify-content: space-between; flex-wrap: wrap; }
        .btn-acao { background: #334155; color: #f472b6; border: 1px solid #ec4899; font-size: 11px; padding: 6px 10px; flex: 1; min-width: 110px; text-align: center; }
        .btn-acao:hover { background: #ec4899; color: white; }
    </style>
</head>
<body>
    <div class="container">
        <h1>❤️ Thanny 2.0 (20 Programações) ❤️</h1>
        <div class="criador-tag">Chefe: Andrey Vannovitt (03/12/2004 - Juiz de Fora, MG) 👑 | Memória Infinita Ativa</div>
        
        <div class="chat-box" id="chatBox">Thanny 2.0 online. 20 módulos ativos, voz neural pronta e memória de longo prazo carregada. O que vamos fazer hoje, chefe?</div>
        
        <div class="input-group">
            <input type="text" id="userInput" placeholder="Converse com sua estagiária..." onkeypress="if(event.key === 'Enter') enviarMensagem()">
            <button onclick="enviarMensagem()">Enviar</button>
        </div>

        <div class="botoes-dinamicos">
            {% for btn in botoes %}
                <button class="btn-acao" onclick="enviarAcao('{{ btn.acao }}')">{{ btn.label }}</button>
            {% endfor %}
        </div>
    </div>

    <script>
        function adicionarTexto(remetente, texto) {
            const box = document.getElementById('chatBox');
            box.innerHTML += \n\n${remetente}: ${texto};
            box.scrollTop = box.scrollHeight;
        }

        function enviarMensagem() {
            const input = document.getElementById('userInput');
            const texto = input.value;
            if(!texto) return;

            adicionarTexto('Andrey (Chefe)', texto);
            input.value = '';

            fetch('/api/chat', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({mensagem: texto, acao: null})
            })
            .then(res => res.json())
            .then(data => adicionarTexto('Thanny 2.0 ❤️', data.resposta));
        }

        function enviarAcao(acao) {
            fetch('/api/chat', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({mensagem: '', acao: acao})
            })
            .then(res => res.json())
            .then(data => adicionarTexto('Thanny 2.0 ❤️', data.resposta));
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_THANNY_20, botoes=DATABASE_THANNY_20["botoes_interface"])

@app.route('/api/chat', methods=['POST'])
def chat():
    dados = request.json
    msg = dados.get('mensagem', '')
    acao = dados.get('acao', None)
    resposta = thanny_master.processar(msg, acao)
    return jsonify({"resposta": resposta})

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
