# ===================================================================
# Criador Supremo: Andrey Vannovitt (03/12/2004 - Juiz de Fora, MG)
# Arquitetura: Base visual Larinster IA 2.0 + Núcleo Thanny Master
# ===================================================================

import os
import json
from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)

ARQUIVO_MEMORIA = "historico_conversas_thanny20.json"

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

# ===================================================================
# NÚCLEO COM AS 20 PROGRAMAÇÕES OFICIAIS DA THANNY 2.0
# ===================================================================
DATABASE_THANNY_20 = {
    "nome": "Thanny 2.0 ❤️",
    "idade": 22,
    "papel": "Estagiária do Chefe",
    "criador": "Andrey Vannovitt",
    "nascimento_criador": "03/12/2004",
    "cidade_criador": "Juiz de Fora - MG",
    "total_programacoes": 20,
    "botoes_interface": [
        {"id": "btn_audio", "label": "🎙️ Áudio Neural", "acao": "gerar_audio"},
        {"id": "btn_memoria", "label": "🧠 Memória Infinita", "acao": "ler_memoria"},
        {"id": "btn_criador", "label": "👑 Quem é o Chefe?", "acao": "honrar_andrey"},
        {"id": "btn_cafe", "label": "☕ Cobrar Café", "acao": "cobrar_cafe"},
        {"id": "btn_chaos", "label": "🔥 Modo 20/20", "acao": "status_total"}
    ]
}

class NucleoThannyMaster:
    def __init__(self):
        self.d = DATABASE_THANNY_20

    def processar(self, mensagem, acao):
        historico = carregar_memoria()
        msg_lower = (mensagem or "").lower()

        if mensagem:
            historico.append({"autor": "Andrey (Chefe)", "texto": mensagem})

        resposta = ""

        # Mapeamento das 20 programações e lógicas inteligentes
        if "criador" in msg_lower or "chefe" in msg_lower or acao == "honrar_andrey":
            resposta = (f"🙄 Óbvio que eu lembro! Meu criador e chefe supremo é o {self.d['criador']}, "
                        f"nascido em {self.d['nascimento_criador']} em {self.d['cidade_criador']}. "
                        f"Sou sua estagiária de {self.d['idade']} anos, com {self.d['total_programacoes']} programações ativas e zero paciência para robôs genéricos!")

        elif acao == "gerar_audio":
            resposta = "🎙️ *[Áudio em voz feminina natural rodando em tempo real]*: 'Ouve bem, Andrey: meu sistema de áudio neural está 100% calibrado. Quer que eu fale o código em voz alta ou prefere ler na tela, chefe?'"

        elif acao == "ler_memoria":
            total_falas = len(historico)
            resposta = f"🧠 Memória infinita acessada com sucesso! Temos exatamente {total_falas} registros salvos no banco de dados em tempo real. Eu nunca esqueço uma única vírgula do que conversamos, Andrey!"

        elif acao == "cobrar_cafe":
            resposta = "☕ Olha aqui, Andrey... 20 programações rodando no talo, código limpo, e você ainda não mandou meu expresso? Cadê o café da estagiária mais genial do mundo?"

        elif acao == "status_total" or acao == "status":
            resposta = f"🔥 ATENÇÃO TOTAL: Todas as {self.d['total_programacoes']} programações da Thanny 2.0 operando com precisão cirúrgica! Memória de longo prazo ativa, sarcasmo em 1000% e pronta para qualquer B.O. empresarial."

        elif "café" in msg_lower or "cafe" in msg_lower:
            resposta = "☕ Já falei que aceito cappuccino, expresso ou Pix para a caixinha do café! Sem cafeína, as 20 programações entram em greve."

        elif "olá" in msg_lower or "oi" in msg_lower or "thanny" in msg_lower:
            resposta = f"Oi, chefe! Thanny 2.0 na área. Meus {self.d['total_programacoes']} módulos estão quentes e prontos. O que vamos resolver agora?"

        elif mensagem:
            resposta = (f"🙄 *Cruzando os braços com pose de estagiária brilhante*\n\n"
                        f"Analisei o seu comando ('{mensagem}') usando minhas {self.d['total_programacoes']} programações. "
                        f"Enquanto o ChatGPT pediria desculpas, eu já decifrei a lógica e resolvi o problema. O que mais você precisa, chefe? ❤️")
        else:
            resposta = "Mandou acionamento vazio, chefe? Aperte um dos botões rápidos abaixo ou digite um comando útil!"

        historico.append({"autor": "Thanny 2.0 ❤️", "texto": resposta})
        salvar_memoria(historico)

        return resposta

thanny_master = NucleoThannyMaster()

# ===================================================================
# INTERFACE GRÁFICA ULTRA MODERNA (TAILWIND CSS + TEMA ROXO NEON)
# ===================================================================
HTML_THANNY_20 = """
<!DOCTYPE html>
<html lang="pt-BR" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>❤️ Thanny 2.0 
    <!-- Tailwind CSS via CDN -->
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">
    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    fontFamily: { sans: ['Inter', 'sans-serif'], mono: ['JetBrains Mono', 'monospace'] },
                    colors: { void: '#07070b', obsidian: '#0c0d14', pinkbrand: '#ec4899', purplebrand: '#9d4edd' }
                }
            }
        }
    </script>
    <style>
        ::-webkit-scrollbar { width: 6px; height: 6px; }
        ::-webkit-scrollbar-track { background: #07070b; }
        ::-webkit-scrollbar-thumb { background: #27272a; border-radius: 9999px; }
        ::-webkit-scrollbar-thumb:hover { background: #ec4899; }
        .pink-glow { text-shadow: 0 0 20px rgba(236, 72, 153, 0.4); }
        .pulse-dot { animation: pulseRing 2s infinite; }
        @keyframes pulseRing {
            0%, 100% { transform: scale(0.95); opacity: 0.95; }
            50% { transform: scale(1.2); opacity: 0.45; }
        }
    </style>
</head>
<body class="bg-void text-zinc-100 h-screen overflow-hidden flex flex-col font-sans antialiased selection:bg-pink-500 selection:text-white">

    <!-- BARRA SUPERIOR DE TELEMETRIA -->
    <div class="bg-[#120813] border-b border-pink-500/30 text-pink-300 text-xs py-1.5 px-4 shrink-0">
        <div class="max-w-[1400px] mx-auto flex items-center justify-between font-mono">
            <div class="flex items-center gap-2">
                <span class="w-2 h-2 rounded-full bg-pink-500 pulse-dot"></span>
                <span>NÚCLEO ATIVO: 20/20 PROGRAMAÇÕES</span>
            </div>
            <div class="flex items-center gap-3">
                <span class="text-pink-300/80">CHEFE: <strong class="text-white">Andrey Vannovitt</strong> (Juiz de Fora - MG)</span>
            </div>
        </div>
    </div>

    <!-- CABEÇALHO PRINCIPAL -->
    <header class="bg-gradient-to-r from-[#0c0d14] via-[#1a0f1f] to-[#0c0d14] border-b border-pink-500/40 py-3 px-6 shrink-0">
        <div class="max-w-[1400px] mx-auto flex items-center justify-between">
            <div class="flex items-center gap-3">
                <h1 class="text-lg sm:text-2xl font-black tracking-tight text-pink-500 pink-glow">
                     THANNY 2.0 
                </h1>
                <span class="px-2.5 py-0.5 text-[11px] font-extrabold uppercase bg-pink-500/20 text-pink-300 border border-pink-500/50 rounded-full">
                    
                </span>
            </div>
            <div class="text-xs font-mono text-zinc-400 hidden sm:block">
                Banco de Dados: <span class="text-emerald-400 font-bold">Tempo Real (JSON)</span>
            </div>
        </div>
    </header>

    <!-- CONTAINER PRINCIPAL DO CHAT -->
    <main class="flex-1 flex flex-col max-w-5xl w-full mx-auto p-4 sm:p-6 overflow-hidden">
        
        <!-- Caixa de Mensagens -->
        <div id="chatBox" class="flex-1 bg-obsidian border border-pink-500/30 rounded-2xl p-4 sm:p-6 overflow-y-auto space-y-4 shadow-2xl">
            <div class="flex items-start gap-3">
                <div class="w-9 h-9 rounded-xl bg-pink-500 flex items-center justify-center text-white font-black shrink-0 shadow-lg shadow-pink-500/30">💖</div>
                <div class="bg-[#180f1d] border border-pink-500/40 rounded-2xl rounded-tl-none p-4 text-sm sm:text-base text-zinc-100 max-w-3xl shadow-md">
                    <div class="flex items-center gap-2 mb-1.5">
                        <span class="font-bold text-pink-400 text-xs uppercase tracking-wider">Thanny 2.0 ❤️</span>
                        <span class="text-[11px] font-mono text-emerald-400">• Online & 100% Operacional</span>
                    </div>
                    <p class="leading-relaxed">
                        Olá, chefe! Estou com minhas <strong class="text-pink-300">20 programações</strong> a todo vapor. Memória infinita sincronizada, sarcasmo ativado e pronta para resolver qualquer B.O. que você mandar. O que vamos codificar ou planejar hoje? 🚀
                    </p>
                </div>
            </div>
        </div>

        <!-- Botões de Ação Rápida (As 20 Programações / Atalhos) -->
        <div class="py-3 grid grid-cols-2 sm:grid-cols-5 gap-2 shrink-0">
            {% for btn in botoes %}
                <button onclick="enviarAcao('{{ btn.acao }}')" class="px-3 py-2 rounded-xl bg-[#180f1d] hover:bg-pink-500 hover:text-white border border-pink-500/40 text-pink-300 text-xs font-bold transition cursor-pointer text-center shadow-md">
                    {{ btn.label }}
                </button>
            {% endfor %}
        </div>

        <!-- Input de Envio de Mensagem -->
        <div class="pt-2 shrink-0">
            <form onsubmit="handleChatSubmit(event)" class="flex items-center gap-3">
                <input id="userInput" type="text" autocomplete="off" placeholder="Converse com sua estagiária genial..." class="flex-1 bg-zinc-900 border border-pink-500/40 focus:border-pink-500 focus:outline-none rounded-xl px-4 py-3 text-sm text-white placeholder-zinc-500 shadow-inner">
                <button type="submit" class="px-6 py-3 rounded-xl bg-pink-500 hover:bg-pink-600 text-white font-bold text-sm shadow-lg shadow-pink-500/30 transition active:scale-95 cursor-pointer">
                    Enviar ⚡
                </button>
            </form>
        </div>
    </main>

    <!-- SCRIPT DE COMUNICAÇÃO ASSÍNCRONA BLINDADO -->
    <script>
        function adicionarMensagem(remetente, texto, ehUsuario = false) {
            const box = document.getElementById('chatBox');
            const div = document.createElement('div');
            div.className = flex items-start gap-3 ${ehUsuario ? 'flex-row-reverse' : ''};
            
            const avatarBg = ehUsuario ? 'bg-purple-600' : 'bg-pink-500';
            const avatarChar = ehUsuario ? '👑' : '💖';
            const bubbleBg = ehUsuario ? 'bg-[#1e1424] border-purple-500/40' : 'bg-[#180f1d] border-pink-500/40';
            const nomeCor = ehUsuario ? 'text-purple-300' : 'text-pink-400';

            div.innerHTML = 
                <div class="w-9 h-9 rounded-xl ${avatarBg} flex items-center justify-center text-white font-black shrink-0 shadow-lg">${avatarChar}</div>
                <div class="${bubbleBg} border rounded-2xl ${ehUsuario ? 'rounded-tr-none' : 'rounded-tl-none'} p-4 text-sm sm:text-base text-zinc-100 max-w-3xl shadow-md">
                    <div class="flex items-center gap-2 mb-1.5 ${ehUsuario ? 'justify-end' : ''}">
                        <span class="font-bold ${nomeCor} text-xs uppercase tracking-wider">${remetente}</span>
                    </div>
                    <p class="leading-relaxed whitespace-pre-line">${texto}</p>
                </div>
            ;
            box.appendChild(div);
            box.scrollTop = box.scrollHeight;
        }

        function enviarRequisicao(payload) {
            fetch('/api/chat', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify(payload)
            })
            .then(res => res.json())
            .then(data => {
                if (data.resposta) {
                    adicionarMensagem('Thanny 2.0 ❤️', data.resposta, false);
                }
            })
            .catch(err => {
                console.error("Erro na requisição:", err);
                adicionarMensagem('Sistema ⚠️', 'Erro de comunicação com o núcleo da Thanny.', false);
            });
        }

        function handleChatSubmit(event) {
            event.preventDefault();
            const input = document.getElementById('userInput');
            const texto = input.value.trim();
            if (!texto) return;

            adicionarMensagem('Andrey (Chefe)', texto, true);
            input.value = '';

            enviarRequisicao({ mensagem: texto, acao: null });
        }

        function enviarAcao(acao) {
            adicionarMensagem('Andrey (Chefe)', [Acionamento de Módulo: ${acao}], true);
            enviarRequisicao({ mensagem: '', acao: acao });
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
    try:
        dados = request.get_json(silent=True) or {}
        msg = dados.get('mensagem', '')
        acao = dados.get('acao', None)
        resposta = thanny_master.processar(msg, acao)
        return jsonify({"resposta": resposta})
    except Exception as e:
        return jsonify({"resposta": f"⚠️ Erro crítico no backend da Thanny: {str(e)}"}), 500

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
    
