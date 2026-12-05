# ===================================================================
# ⚡ Thanny — Inteligência & Soluções ⚡
# Criador Supremo: Andrey Vannovitt (03/12/2004 - Juiz de Fora, MG)
# Arquitetura: Núcleo Oficial Thanny Master (Multi-Aba + Gemini API)
# ===================================================================

import os
import json
import urllib.request
import urllib.error
from flask import Flask, render_template_string, request, jsonify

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
        
        url = f"https://generativelanguage.googleapis.com/v1models/gemini-1.5-flash:generateContent?key={api_key}"
        # Fallback para endpoint v1beta se necessário
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}"
        
        headers = {'Content-Type': 'application/json'}
        data = {
            "contents": [{
                "parts": [{"text": f"Você é a Thanny, uma CEO humana, inteligente, levemente sarcástica, espirituosa e 100% resolutiva. Responda com naturalidade humana, sem robótica. Contexto do criador: Andrey Vannovitt, 03/12/2004, Juiz de Fora - MG. Pergunta do usuário: {prompt}"}]
            }]
        }
        
        try:
            req = urllib.request.Request(url, data=json.dumps(data).encode('utf-8'), headers=headers, method='POST')
            with urllib.request.urlopen(req, timeout=10) as response:
                res_data = json.loads(response.read().decode('utf-8'))
                return res_data['candidates'][0]['content']['parts'][0]['text']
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
        
        # Lógicas nativas da Thanny se não usar IA ou para ações específicas
        if not resposta:
            if "criador" in msg_lower or "chefe" in msg_lower or "quem é você" in msg_lower or "quem criou" in msg_lower:
                resposta = f"Ah, quer saber sobre minha origem? Fui criada pelo {self.criador}, que nasceu em {self.nascimento_criador} lá em {self.cidade_criador}. E sim, eu mando em tudo por aqui!"

            elif acao == "gerar_audio":
                resposta = "🎙️ *[Áudio simulado]*: 'Olha só, chefe, minha voz neural está tinindo. Quer que eu dote o código em voz alta ou prefere resolver isso lendo mesmo?'"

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

# ===================================================================
# INTERFACE GRÁFICA MULTI-ABA (PALETA: DOURADO, ROXO, AZUL CIANO, VERDE)
# ===================================================================
HTML_THANNY = """
<!DOCTYPE html>
<html lang="pt-BR" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>⚡ Thanny — Inteligência & Soluções ⚡</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">
    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    fontFamily: { sans: ['Inter', 'sans-serif'], mono: ['JetBrains Mono', 'monospace'] },
                    colors: { 
                        void: '#050508', 
                        obsidian: '#0b0c10', 
                        goldbrand: '#f59e0b', 
                        purplebrand: '#8b5cf6', 
                        cyanbrand: '#06b6d4',
                        greenbrand: '#10b981'
                    }
                }
            }
        }
    </script>
    <style>
        ::-webkit-scrollbar { width: 6px; height: 6px; }
        ::-webkit-scrollbar-track { background: #050508; }
        ::-webkit-scrollbar-thumb { background: #1f2937; border-radius: 9999px; }
        ::-webkit-scrollbar-thumb:hover { background: #06b6d4; }
        .gold-glow { text-shadow: 0 0 15px rgba(245, 158, 11, 0.4); }
        .cyan-glow { text-shadow: 0 0 15px rgba(6, 182, 212, 0.4); }
        .pulse-dot { animation: pulseRing 2s infinite; }
        @keyframes pulseRing {
            0%, 100% { transform: scale(0.95); opacity: 0.95; }
            50% { transform: scale(1.2); opacity: 0.45; }
        }
    </style>
</head>
<body class="bg-void text-zinc-100 h-screen overflow-hidden flex flex-col font-sans antialiased selection:bg-cyan-500 selection:text-black">

    <!-- BARRA SUPERIOR DE TELEMETRIA EM TEMPO REAL (PRIVADA) -->
    <div class="bg-[#0c0d12] border-b border-purple-500/20 text-zinc-300 text-xs py-1.5 px-4 shrink-0">
        <div class="max-w-[1400px] mx-auto flex flex-wrap items-center justify-between font-mono gap-2">
            <div class="flex items-center gap-2">
                <span class="w-2.5 h-2.5 rounded-full bg-greenbrand pulse-dot"></span>
                <span class="text-greenbrand font-bold">SISTEMA OPERACIONAL: ONLINE</span>
            </div>
            <div id="telemetria" class="flex items-center gap-4 text-cyanbrand">
                <span>📅 <span id="dataHora">Carregando...</span></span>
                <span>🌡️ <span id="sensacaoTermica">Juiz de Fora: 24°C (Estável)</span></span>
            </div>
        </div>
    </div>

    <!-- CABEÇALHO COM ABAS DE NAVEGAÇÃO -->
    <header class="bg-gradient-to-r from-obsidian via-[#130b24] to-obsidian border-b border-goldbrand/30 py-3 px-6 shrink-0">
        <div class="max-w-[1400px] mx-auto flex flex-col md:flex-row items-center justify-between gap-4">
            <div class="flex items-center gap-3">
                <h1 class="text-xl sm:text-2xl font-black tracking-tight text-goldbrand gold-glow">
                    ⚡ Thanny Core ⚡
                </h1>
                <span class="px-2.5 py-0.5 text-[11px] font-extrabold uppercase bg-cyanbrand/10 text-cyanbrand border border-cyanbrand/30 rounded-full">
                    Humana & Resolutiva
                </span>
            </div>
            
            <!-- ABAS DE NAVEGAÇÃO -->
            <nav class="flex flex-wrap items-center gap-2 font-medium text-xs">
                <button onclick="mudarAba('chat')" id="tab-chat" class="px-3 py-2 rounded-xl bg-purplebrand text-white shadow-lg shadow-purplebrand/30 transition cursor-pointer">💬 Chat Geral</button>
                <button onclick="mudarAba('estrategia')" id="tab-estrategia" class="px-3 py-2 rounded-xl bg-obsidian hover:bg-purplebrand/20 text-zinc-300 border border-purplebrand/30 transition cursor-pointer">📈 Estratégias</button>
                <button onclick="mudarAba('notas')" id="tab-notas" class="px-3 py-2 rounded-xl bg-obsidian hover:bg-purplebrand/20 text-zinc-300 border border-purplebrand/30 transition cursor-pointer">📝 Solucionador de Notas</button>
                <button onclick="mudarAba('config')" id="tab-config" class="px-3 py-2 rounded-xl bg-obsidian hover:bg-cyanbrand/20 text-cyanbrand border border-cyanbrand/30 transition cursor-pointer">🔑 Gemini API</button>
            </nav>
        </div>
    </header>

    <!-- CONTEÚDO PRINCIPAL (ABAS) -->
    <main class="flex-1 flex flex-col max-w-5xl w-full mx-auto p-4 sm:p-6 overflow-hidden">
        
        <!-- ABA 1: CHAT GERAL -->
        <div id="content-chat" class="flex-1 flex flex-col overflow-hidden space-y-4">
            <div id="chatBox" class="flex-1 bg-obsidian border border-purplebrand/30 rounded-2xl p-4 sm:p-6 overflow-y-auto space-y-4 shadow-2xl">
                <div class="flex items-start gap-3">
                    <div class="w-9 h-9 rounded-xl bg-gradient-to-br from-purplebrand to-cyanbrand flex items-center justify-center text-white font-black shrink-0 shadow-lg">⚡</div>
                    <div class="bg-[#121019] border border-purplebrand/30 rounded-2xl rounded-tl-none p-4 text-sm sm:text-base text-zinc-100 max-w-3xl shadow-md">
                        <div class="flex items-center gap-2 mb-1.5">
                            <span class="font-bold text-cyanbrand text-xs uppercase tracking-wider">Thanny</span>
                            <span class="text-[11px] font-mono text-greenbrand">• Pronta para resolver</span>
                        </div>
                        <p class="leading-relaxed">
                            Oi! Estou por aqui. Sem robôtica e sem enrolação, pode mandar sua dúvida, código ou B.O. empresarial que a gente resolve agora. O que manda?
                        </p>
                    </div>
                </div>
            </div>

            <!-- Botões de Ação Rápida no Chat -->
            <div class="py-2 flex flex-wrap gap-2 shrink-0">
                <input type="file" id="imageInput" accept="image/*" class="hidden" onchange="handleImageUpload(event)">
                <button onclick="acionarBotao('gerar_audio')" class="px-3 py-2 rounded-xl bg-obsidian hover:bg-purplebrand hover:text-white border border-purplebrand/40 text-purple-300 text-xs font-bold transition cursor-pointer shadow-md">
                    🎙️ Áudio Neural
                </button>
                <button onclick="document.getElementById('imageInput').click()" class="px-3 py-2 rounded-xl bg-obsidian hover:bg-cyanbrand hover:text-black border border-cyanbrand/40 text-cyanbrand text-xs font-bold transition cursor-pointer shadow-md">
                    📷 Enviar Imagem
                </button>
            </div>

            <!-- Input de Envio de Mensagem -->
            <div class="pt-1 shrink-0">
                <form onsubmit="handleChatSubmit(event)" class="flex items-center gap-3">
                    <input id="userInput" type="text" autocomplete="off" placeholder="Converse com a Thanny..." class="flex-1 bg-zinc-900 border border-purplebrand/40 focus:border-cyanbrand focus:outline-none rounded-xl px-4 py-3 text-sm text-white placeholder-zinc-500 shadow-inner">
                    <button type="submit" class="px-6 py-3 rounded-xl bg-gradient-to-r from-purplebrand to-cyanbrand hover:opacity-90 text-white font-bold text-sm shadow-lg shadow-purplebrand/30 transition active:scale-95 cursor-pointer">
                        Enviar ⚡
                    </button>
                </form>
            </div>
        </div>

        <!-- ABA 2: GERADOR DE ESTRATÉGIAS -->
        <div id="content-estrategia" class="flex-1 flex flex-col overflow-hidden space-y-4 hidden">
            <div class="bg-obsidian border border-goldbrand/30 rounded-2xl p-6 shadow-2xl flex-1 overflow-y-auto">
                <h2 class="text-lg font-bold text-goldbrand mb-3 flex items-center gap-2">📈 Gerador de Estratégias Corporativas</h2>
                <p class="text-sm text-zinc-400 mb-4">Insira o objetivo ou problema de negócio para estruturarmos uma estratégia cirúrgica.</p>
                <textarea id="inputEstrategia" rows="4" placeholder="Ex: Como escalar um SaaS em Juiz de Fora sem gastar em anúncios..." class="w-full bg-zinc-900 border border-goldbrand/40 focus:border-goldbrand focus:outline-none rounded-xl p-4 text-sm text-white placeholder-zinc-500 mb-3"></textarea>
                <button onclick="executarAbaEstrategia()" class="px-6 py-3 rounded-xl bg-goldbrand hover:bg-amber-600 text-black font-extrabold text-sm shadow-lg shadow-goldbrand/30 transition cursor-pointer">
                    Gerar Estratégia 🚀
                </button>
                <div id="resultadoEstrategia" class="mt-6 p-4 bg-[#121019] border border-goldbrand/30 rounded-xl text-sm text-zinc-200 whitespace-pre-line hidden"></div>
            </div>
        </div>

        <!-- ABA 3: SOLUCIONADOR DE NOTAS -->
        <div id="content-notas" class="flex-1 flex flex-col overflow-hidden space-y-4 hidden">
            <div class="bg-obsidian border border-greenbrand/30 rounded-2xl p-6 shadow-2xl flex-1 overflow-y-auto">
                <h2 class="text-lg font-bold text-greenbrand mb-3 flex items-center gap-2">📝 Solucionador & Auditor de Notas</h2>
                <p class="text-sm text-zinc-400 mb-4">Cole o texto, rascunho de nota fiscal, código ou cálculo que você precisa auditar ou corrigir.</p>
                <textarea id="inputNotas" rows="4" placeholder="Cole aqui o conteúdo da nota ou cálculo..." class="w-full bg-zinc-900 border border-greenbrand/40 focus:border-greenbrand focus:outline-none rounded-xl p-4 text-sm text-white placeholder-zinc-500 mb-3"></textarea>
                <button onclick="executarAbaNotas()" class="px-6 py-3 rounded-xl bg-greenbrand hover:bg-emerald-600 text-black font-extrabold text-sm shadow-lg shadow-greenbrand/30 transition cursor-pointer">
                    Solucionar Nota / Texto 🔍
                </button>
                <div id="resultadoNotas" class="mt-6 p-4 bg-[#121019] border border-greenbrand/30 rounded-xl text-sm text-zinc-200 whitespace-pre-line hidden"></div>
            </div>
        </div>

        <!-- ABA 4: CONFIGURAÇÃO GEMINI API -->
        <div id="content-config" class="flex-1 flex flex-col overflow-hidden space-y-4 hidden">
            <div class="bg-obsidian border border-cyanbrand/30 rounded-2xl p-6 shadow-2xl flex-1 overflow-y-auto">
                <h2 class="text-lg font-bold text-cyanbrand mb-3 flex items-center gap-2">🔑 Configuração da Gemini API Key</h2>
                <p class="text-sm text-zinc-400 mb-4">Insira sua chave da API do Google Gemini para ativar o raciocínio em tempo real da Thanny.</p>
                <input id="inputApiKey" type="password" placeholder="Cole sua AIzaSy... aqui" class="w-full bg-zinc-900 border border-cyanbrand/40 focus:border-cyanbrand focus:outline-none rounded-xl p-4 text-sm text-white placeholder-zinc-500 mb-3 font-mono">
                <button onclick="salvarApiKey()" class="px-6 py-3 rounded-xl bg-cyanbrand hover:bg-cyan-500 text-black font-extrabold text-sm shadow-lg shadow-cyanbrand/30 transition cursor-pointer">
                    Salvar Chave API 💾
                </button>
                <div id="statusConfig" class="mt-4 text-xs font-mono text-greenbrand"></div>
            </div>
        </div>
    </main>

    <!-- SCRIPT DE NAVEGAÇÃO E REQUISIÇÕES BLINDADO -->
    <script>
        // Relógio e Data em Tempo Real
        function atualizarRelogio() {
            const agora = new Date();
            const opciones = { day: '2-digit', month: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit', second: '2-digit' };
            document.getElementById('dataHora').innerText = agora.toLocaleDateString('pt-BR', opciones);
        }
        setInterval(atualizarRelogio, 1000);
        atualizarRelogio();

        // Sistema de Abas
        function mudarAba(aba) {
            ['chat', 'estrategia', 'notas', 'config'].forEach(a => {
                document.getElementById(content-${a}).classList.add('hidden');
                document.getElementById(tab-${a}).className = "px-3 py-2 rounded-xl bg-obsidian hover:bg-purplebrand/20 text-zinc-300 border border-purplebrand/30 transition cursor-pointer";
            });
            document.getElementById(content-${aba}).classList.remove('hidden');
            document.getElementById(tab-${aba}).className = "px-3 py-2 rounded-xl bg-purplebrand text-white shadow-lg shadow-purplebrand/30 transition cursor-pointer";
        }

        function adicionarMensagem(remetente, texto, ehUsuario = false) {
            const box = document.getElementById('chatBox');
            const div = document.createElement('div');
            div.className = flex items-start gap-3 ${ehUsuario ? 'flex-row-reverse' : ''};
                         
            const avatarBg = ehUsuario ? 'bg-cyanbrand' : 'bg-gradient-to-br from-purplebrand to-cyanbrand';
            const avatarChar = ehUsuario ? '👑' : '⚡';
            const bubbleBg = ehUsuario ? 'bg-[#181525] border-cyanbrand/40' : 'bg-[#121019] border-purplebrand/40';
            const nomeCor = ehUsuario ? 'text-cyanbrand' : 'text-purple-300';

            div.innerHTML = 
                <div class="w-9 h-9 rounded-xl ${avatarBg} flex items-center justify-center text-white font-black shrink-0 shadow-lg">${avatarChar}</div>
                <div class="${bubbleBg} border rounded-2xl ${ehUsuario ? 'rounded-tr-none' : 'rounded-tl-none'} p-4 text-sm sm:text-base text-zinc-100 max-w-3xl shadow-md">
                    <div class="flex items-center gap-2 mb-1.5 ${ehUsuario ? 'justify-end' : ''}">
                        <span class="font-bold ${nomeCor} text-xs uppercase tracking-wider">${remetente}</span>
                    </div>
                    <p class="leading-relaxed whitespace-pre-line">$
