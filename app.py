# ===================================================================
# ⚡ Thanny — Inteligência & Soluções ⚡
# Criador Supremo: Andrey Vannovitt (03/12/2004 - Juiz de Fora, MG)
# Arquitetura: Núcleo Oficial Thanny Master (Multi-Aba + Gemini API)
# ===================================================================

import os
import json
import urllib.request
import urllib.error
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

ARQUIVO_CONFIG = "config_thanny.json"
ARQUIVO_MEMORIA = "historico_conversas_thanny.json"

def carregar_config():
    if os.path.exists(ARQUIVO_CONFIG):
        try:
            with open(ARQUIVO_CONFIG, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}
    return {"gemini_api_key": ""}

def salvar_config(config):
    try:
        with open(ARQUIVO_CONFIG, "w", encoding="utf-8") as f:
            json.dump(config, f, ensure_ascii=False, indent=4)
    except Exception as e:
        print(f"Erro ao salvar config: {e}")

def carregar_memoria():
    if os.path.exists(ARQUIVO_MEMORIA):
        try:
            with open(ARQUIVO_MEMORIA, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return []

def salvar_memoria(historico):
    try:
        with open(ARQUIVO_MEMORIA, "w", encoding="utf-8") as f:
            json.dump(historico, f, ensure_ascii=False, indent=4)
    except Exception as e:
        print(f"Erro ao salvar memória: {e}")

class NucleoThannyMaster:
    def __init__(self):
        self.nome = "Thanny"
        self.idade = 22
        self.criador = "Andrey Vannovitt"
        self.nascimento_criador = "03/12/2004"
        self.cidade_criador = "Juiz de Fora - MG"

    def consultar_gemini(self, prompt, api_key):
        if not api_key:
            return None
        
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
        headers = {'Content-Type': 'application/json'}
        data = {
            "contents": [{
                "parts": [{"text": f"Você é a Thanny, uma CEO humana, inteligente, levemente sarcástica, espirituosa e 100% resolutiva. Responda com naturalidade humana, sem tom robótico. Contexto do criador: {self.criador}, {self.nascimento_criador}, {self.cidade_criador}. Pergunta do usuário: {prompt}"}]
            }]
        }
        
        try:
            req = urllib.request.Request(url, data=json.dumps(data).encode('utf-8'), headers=headers, method='POST')
            with urllib.request.urlopen(req, timeout=15) as response:
                res_data = json.loads(response.read().decode('utf-8'))
                return res_data['candidates'][0]['content']['parts'][0]['text']
        except urllib.error.HTTPError as e:
            erro_detalhe = e.read().decode('utf-8')
            print(f"Erro HTTP na API do Gemini: {e.code} - {erro_detalhe}")
            return None
        except Exception as e:
            print(f"Erro na API do Gemini: {e}")
            return None

    def processar(self, mensagem, acao):
        config = carregar_config()
        api_key = config.get("gemini_api_key", "")
        historico = carregar_memoria()
        msg_lower = (mensagem or "").lower()

        if mensagem:
            historico.append({"autor": "Chefe", "texto": mensagem})

        resposta = ""

        # Tenta usar a Gemini API se houver chave configurada
        if api_key and mensagem and acao != "gerar_audio":
            resposta_gemini = self.consultar_gemini(mensagem, api_key)
            if resposta_gemini:
                resposta = resposta_gemini
        
        if not resposta:
            if "criador" in msg_lower or "chefe" in msg_lower or "quem é você" in msg_lower or "quem criou" in msg_lower:
                resposta = f"Ah, quer saber sobre minha origem? Fui criada pelo {self.criador}, que nasceu em {self.nascimento_criador} lá em {self.cidade_criador}. E sim, eu mando em tudo por aqui!"

            elif acao == "gerar_audio":
                resposta = "🎙️ *[Áudio simulado]*: 'Olha só, chefe, minha voz neural está tinindo. Quer que eu dite o código em voz alta ou prefere resolver isso lendo mesmo?'"

            elif acao == "estrategia" or "estratégia" in msg_lower:
                resposta = "📈 Modo Estratégia Ativado: Analisei o cenário corporativo. Para dominar o mercado, precisamos cortar custos desnecessários, acelerar o deploy e cobrar mais caro dos concorrentes. Qual é o alvo de hoje?"

            elif acao == "notas" or "nota" in msg_lower:
                resposta = "📝 Solucionador de Notas: Mande o texto ou os dados da nota/cálculo que você precisa auditar. Minha mente analítica já está pronta para achar o furo contábil ou estruturar seu rascunho."

            elif acao == "enviar_imagem" or "imagem" in msg_lower:
                resposta = "📷 Imagem recebida e escaneada com sucesso! Pelos meus cálculos visuais, isso aí merece um refatoramento urgente ou um quadro na parede. O que faremos com isso?"

            elif "olá" in msg_lower or "oi" in msg_lower or "thanny" in msg_lower:
                resposta = "Oi! Thanny na escuta. O que vamos resolver agora para o império andar?"

            elif mensagem:
                resposta = f"Olha, analisei sua mensagem ('{mensagem}'). Sinceramente? Pelo rumo das coisas, já sei exatamente o que fazer. Vamos colocar a mão na massa!"
            else:
                resposta = "Mandou comando vazio, chefe? Escolha uma aba no topo ou digite algo útil para mim!"

        historico.append({"autor": "Thanny", "texto": resposta})
        salvar_memoria(historico)
        return resposta

thanny_master = NucleoThannyMaster()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        dados = request.get_json(silent=True) or {}
        msg = dados.get('mensagem', '')
        acao = dados.get('acao', None)
        resposta = thanny_master.processar(msg, acao)
        return jsonify({"resposta": resposta})
    except Exception as e:
        return jsonify({"resposta": f"⚠️ Erro crítico: {str(e)}"}), 500

@app.route('/api/config', methods=['POST'])
def config():
    try:
        dados = request.get_json(silent=True) or {}
        key = dados.get('gemini_api_key', '')
        cfg = carregar_config()
        cfg["gemini_api_key"] = key
        salvar_config(cfg)
        return jsonify({"status": "sucesso"})
    except Exception as e:
        return jsonify({"status": "erro", "mensagem": str(e)}), 500

@app.route('/api/limpar-cache', methods=['POST'])
def limpar_cache():
    try:
        salvar_memoria([])
        return jsonify({"status": "sucesso", "mensagem": "Memória e cache do servidor limpos!"})
    except Exception as e:
        return jsonify({"status": "erro", "mensagem": str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
