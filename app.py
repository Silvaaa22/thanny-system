# ===================================================================
# ⚡ Thanny — Inteligência & Soluções ⚡
# Criador Supremo: Andrey Vannovitt (03/12/2004)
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
        self.local_criador = "Ceará, Brasil"

    def consultar_gemini(self, prompt, api_key):
        if not api_key:
            return None

        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
        headers = {"Content-Type": "application/json"}
        instrucao = (
            f"Você é a Thanny, uma CEO humana, inteligente, levemente sarcástica, "
            f"espirituosa e 100% resolutiva. Responda com naturalidade humana, sem tom robótico. "
            f"Contexto do criador: {self.criador}, nascido em {self.nascimento_criador} ({self.local_criador})."
        )
        data = {
            "contents": [{
                "parts": [{"text": f"{instrucao}\n\nMensagem do usuário: {prompt}"}]
            }]
        }

        try:
            req = urllib.request.Request(
                url,
                data=json.dumps(data).encode("utf-8"),
                headers=headers,
                method="POST"
            )
            with urllib.request.urlopen(req, timeout=20) as response:
                res_data = json.loads(response.read().decode("utf-8"))
                return res_data["candidates"][0]["content"]["parts"][0]["text"]
        except urllib.error.HTTPError as e:
            erro_detalhe = e.read().decode("utf-8", errors="replace")
            print(f"Erro HTTP na API do Gemini: {e.code} - {erro_detalhe}")
            return None
        except Exception as e:
            print(f"Erro na API do Gemini: {e}")
            return None

    def processar(self, mensagem, acao, api_key_externa=""):
        config = carregar_config()
        api_key = (api_key_externa or os.environ.get("GEMINI_API_KEY") or config.get("gemini_api_key", "")).strip()
        historico = carregar_memoria()
        msg_lower = (mensagem or "").lower()

        registro_usuario = mensagem or (f"[Ação: {acao}]" if acao else "")
        if registro_usuario:
            historico.append({"autor": "Chefe", "texto": registro_usuario})

        resposta = ""

        # Usa a Gemini API se houver chave configurada e mensagem/ação válida
        prompt_efetivo = mensagem or (
            "O usuário iniciou uma chamada de voz com você. Responda de forma curta, direta e natural."
            if acao == "ligacao"
            else ""
        )
        if api_key and prompt_efetivo:
            resposta_gemini = self.consultar_gemini(prompt_efetivo, api_key)
            if resposta_gemini:
                resposta = resposta_gemini

        if not resposta:
            if any(k in msg_lower for k in ["criador", "chefe", "quem é você", "quem criou"]):
                resposta = (
                    f"Ah, quer saber sobre minha origem? Fui criada pelo {self.criador}, "
                    f"que nasceu em {self.nascimento_criador} ({self.local_criador}). E sim, a gente resolve tudo por aqui!"
                )
            elif acao == "gerar_audio":
                resposta = "🎙️ Gravação de áudio ativa! Use o botão Gravar Áudio para falar direto pelo microfone."
            elif acao == "ligacao":
                resposta = "📞 Alô, chefe! Thanny na linha. Pode falar, o que vamos resolver agora?"
            elif acao == "estrategia" or "estratégia" in msg_lower:
                resposta = (
                    "📈 Modo Estratégia Ativado: Para escalar com consistência, foque em eliminar gargalos, "
                    "validar rápido com usuários reais e proteger a margem. Qual é o foco de hoje?"
                )
            elif acao == "notas" or "nota" in msg_lower:
                resposta = (
                    "📝 Solucionador de Notas: Cole o texto, cálculo ou rascunho que você precisa auditar "
                    "ou organizar que eu reviso ponto a ponto."
                )
            elif acao == "enviar_imagem" or "imagem" in msg_lower:
                resposta = "📷 Imagem recebida! O que você quer analisar ou extrair dela?"
            elif any(s in msg_lower for s in ["olá", "oi", "thanny", "alô"]):
                resposta = "Oi! Thanny na escuta. O que vamos resolver agora?"
            elif mensagem:
                resposta = (
                    f"Recebi sua mensagem ('{mensagem}'). Se quiser respostas completas com IA, "
                    f"confira se sua chave da Gemini API está salva na aba 🔑 API Key."
                )
            else:
                resposta = "Comando vazio, chefe? Escolha uma aba ou digite o que você precisa."

        historico.append({"autor": "Thanny", "texto": resposta})
        salvar_memoria(historico)
        return resposta


thanny_master = NucleoThannyMaster()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    try:
        dados = request.get_json(silent=True) or {}
        msg = dados.get("mensagem", "")
        acao = dados.get("acao", None)
        api_key_req = dados.get("gemini_api_key", "")
        resposta = thanny_master.processar(msg, acao, api_key_req)
        return jsonify({"resposta": resposta})
    except Exception as e:
        return jsonify({"resposta": f"⚠️ Erro crítico: {str(e)}"}), 500


@app.route("/api/config", methods=["POST"])
def config():
    try:
        dados = request.get_json(silent=True) or {}
        key = (dados.get("gemini_api_key", "") or "").strip()
        cfg = carregar_config()
        cfg["gemini_api_key"] = key
        salvar_config(cfg)
        return jsonify({"status": "sucesso"})
    except Exception as e:
        return jsonify({"status": "erro", "mensagem": str(e)}), 500


@app.route("/api/limpar-cache", methods=["POST"])
def limpar_cache():
    try:
        salvar_memoria([])
        return jsonify({"status": "sucesso", "mensagem": "Memória e cache do servidor limpos!"})
    except Exception as e:
        return jsonify({"status": "erro", "mensagem": str(e)}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
    
