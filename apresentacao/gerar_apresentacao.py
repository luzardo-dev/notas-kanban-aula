from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE, MSO_CONNECTOR
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "Notas Kanban com Firebase - do zero ao deploy.pptx"
SCREENSHOT = ROOT / "assets" / "tela-quadro-kanban.png"

W, H = Inches(13.333), Inches(7.5)
COLORS = {
    "bg": RGBColor(246, 247, 252),
    "ink": RGBColor(24, 31, 49),
    "muted": RGBColor(96, 107, 130),
    "purple": RGBColor(91, 76, 240),
    "purple2": RGBColor(140, 94, 245),
    "orange": RGBColor(255, 166, 43),
    "blue": RGBColor(65, 112, 237),
    "green": RGBColor(37, 166, 105),
    "white": RGBColor(255, 255, 255),
    "border": RGBColor(218, 223, 236),
    "dark": RGBColor(17, 20, 31),
}

prs = Presentation()
prs.slide_width = W
prs.slide_height = H
blank = prs.slide_layouts[6]


def rect(slide, x, y, w, h, color, radius=False, line=None):
    shape = slide.shapes.add_shape(
        MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE if radius else MSO_AUTO_SHAPE_TYPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h),
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    if line:
        shape.line.color.rgb = line
    else:
        shape.line.fill.background()
    return shape


def text(slide, value, x, y, w, h, size=24, color=None, bold=False,
         font="Aptos", align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.vertical_anchor = valign
    p = frame.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = value
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color or COLORS["ink"]
    return box


def header(slide, title, kicker=None, number=None, dark=False):
    color = COLORS["white"] if dark else COLORS["ink"]
    muted = RGBColor(190, 196, 215) if dark else COLORS["muted"]
    if kicker:
        text(slide, kicker.upper(), 0.7, 0.35, 8, 0.35, 10, COLORS["purple"] if not dark else RGBColor(167, 153, 255), True)
    text(slide, title, 0.7, 0.72, 11.9, 0.85, 28, color, True)
    if number is not None:
        text(slide, f"{number:02d}", 12.0, 0.38, 0.6, 0.3, 10, muted, True, align=PP_ALIGN.RIGHT)


def footer(slide, number, dark=False):
    color = RGBColor(166, 174, 195) if dark else COLORS["muted"]
    text(slide, "Notas Kanban • Firebase na prática", 0.7, 7.13, 5, 0.2, 8, color)
    text(slide, str(number), 12.0, 7.13, 0.6, 0.2, 8, color, align=PP_ALIGN.RIGHT)


def base(title, kicker, number, dark=False):
    slide = prs.slides.add_slide(blank)
    rect(slide, 0, 0, 13.333, 7.5, COLORS["dark"] if dark else COLORS["bg"])
    header(slide, title, kicker, number, dark)
    footer(slide, number, dark)
    return slide


def bullets(slide, items, x, y, w, h, size=20, color=None, accent=None):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    for i, item in enumerate(items):
        p = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
        p.text = item
        p.font.name = "Aptos"
        p.font.size = Pt(size)
        p.font.color.rgb = color or COLORS["ink"]
        p.space_after = Pt(14)
        p.level = 0
        p.text = f"●  {item}"
        for run in p.runs:
            run.font.color.rgb = color or COLORS["ink"]
    return box


def pill(slide, label, x, y, w, color):
    rect(slide, x, y, w, 0.45, color, True)
    text(slide, label, x, y + 0.03, w, 0.35, 11, COLORS["white"], True, align=PP_ALIGN.CENTER)


def card(slide, title_value, body, x, y, w, h, accent):
    rect(slide, x, y, w, h, COLORS["white"], True, COLORS["border"])
    rect(slide, x, y, 0.08, h, accent, True)
    text(slide, title_value, x + 0.28, y + 0.25, w - 0.5, 0.4, 17, COLORS["ink"], True)
    text(slide, body, x + 0.28, y + 0.75, w - 0.5, h - 0.95, 13, COLORS["muted"])


# 1
s = prs.slides.add_slide(blank)
rect(s, 0, 0, 13.333, 7.5, COLORS["dark"])
rect(s, 0, 0, 4.7, 7.5, COLORS["purple"])
text(s, "NK", 0.85, 0.75, 1.2, 1.0, 34, COLORS["white"], True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
text(s, "NOTAS KANBAN", 0.85, 2.15, 3.2, 0.5, 12, COLORS["white"], True)
text(s, "Firebase\ndo zero ao deploy", 0.85, 2.75, 3.4, 2.0, 35, COLORS["white"], True)
text(s, "Autenticação • Firestore • Regras • Drag-and-drop • Hosting", 5.35, 2.1, 6.8, 1.2, 22, COLORS["white"], True)
text(s, "Projeto de referência para Desenvolvimento Web", 5.35, 3.55, 6.6, 0.5, 16, RGBColor(190, 196, 215))
pill(s, "PENDENTE", 5.35, 4.65, 1.6, COLORS["orange"])
pill(s, "DESENVOLVIMENTO", 7.15, 4.65, 2.25, COLORS["blue"])
pill(s, "CONCLUÍDO", 9.6, 4.65, 1.65, COLORS["green"])
text(s, "SENAC • aplicação completa em JavaScript", 5.35, 6.5, 6, 0.3, 11, RGBColor(166, 174, 195))

# 2
s = base("O produto que vamos construir", "resultado", 2)
if SCREENSHOT.exists():
    s.shapes.add_picture(str(SCREENSHOT), Inches(0.85), Inches(1.65), width=Inches(11.65))
rect(s, 9.45, 5.85, 2.65, 0.6, COLORS["purple"], True)
text(s, "Dados privados por usuário", 9.58, 5.99, 2.38, 0.25, 11, COLORS["white"], True, align=PP_ALIGN.CENTER)

# 3
s = base("Por que um bloco de notas Kanban?", "problema", 3)
card(s, "Notas soltas", "Guardam informação, mas não mostram o andamento do trabalho.", 0.85, 1.8, 3.7, 2.0, COLORS["orange"])
card(s, "Kanban", "Transforma cada nota em uma tarefa visível dentro de um fluxo.", 4.8, 1.8, 3.7, 2.0, COLORS["blue"])
card(s, "Conta individual", "Cada estudante entra e acessa somente as próprias anotações.", 8.75, 1.8, 3.7, 2.0, COLORS["green"])
text(s, "Pergunta-guia", 0.85, 4.55, 2.0, 0.4, 13, COLORS["purple"], True)
text(s, "Como transformar uma interface bonita em uma aplicação realmente segura e persistente?", 0.85, 5.0, 10.8, 0.9, 25, COLORS["ink"], True)

# 4
s = base("Objetivos de aprendizagem", "ao final", 4)
bullets(s, [
    "Autenticar usuários com e-mail e senha",
    "Criar um CRUD no Cloud Firestore",
    "Escutar alterações em tempo real",
    "Proteger dados por UID nas regras",
    "Testar localmente com emuladores",
    "Publicar regras e site no Hosting",
], 0.95, 1.7, 5.6, 4.8, 21)
rect(s, 7.1, 1.75, 5.2, 4.35, COLORS["surface"] if "surface" in COLORS else COLORS["white"], True, COLORS["border"])
text(s, "Ciclo completo", 7.55, 2.15, 4.3, 0.5, 22, COLORS["ink"], True, align=PP_ALIGN.CENTER)
for i, (label, color) in enumerate([("IDEIA", COLORS["orange"]), ("CÓDIGO", COLORS["blue"]), ("TESTE", COLORS["purple"]), ("DEPLOY", COLORS["green"])]):
    y = 2.95 + i * 0.68
    pill(s, label, 8.15, y, 3.1, color)

# 5
s = base("Arquitetura da solução", "visão técnica", 5)
for x, title_value, body, color in [
    (0.8, "Navegador", "HTML + CSS + JavaScript\nVite", COLORS["blue"]),
    (5.05, "Firebase", "Authentication\nCloud Firestore", COLORS["orange"]),
    (9.25, "Produção", "Security Rules\nFirebase Hosting", COLORS["green"]),
]:
    card(s, title_value, body, x, 2.1, 3.25, 2.45, color)
for x1, x2 in [(4.05, 5.05), (8.3, 9.25)]:
    line = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(3.3), Inches(x2), Inches(3.3))
    line.line.color.rgb = COLORS["purple"]
    line.line.width = Pt(3)
text(s, "A interface nunca é a fronteira de segurança.", 2.2, 5.25, 8.9, 0.6, 22, COLORS["purple"], True, align=PP_ALIGN.CENTER)

# 6
s = base("Fluxo do usuário", "experiência", 6)
steps = ["Criar conta", "Entrar", "Criar nota", "Mover", "Editar", "Sair"]
for i, label in enumerate(steps):
    x = 0.7 + i * 2.05
    rect(s, x, 2.55, 1.55, 1.15, COLORS["white"], True, COLORS["border"])
    text(s, str(i + 1), x + 0.12, 2.67, 0.35, 0.35, 12, COLORS["purple"], True, align=PP_ALIGN.CENTER)
    text(s, label, x + 0.2, 3.05, 1.15, 0.35, 13, COLORS["ink"], True, align=PP_ALIGN.CENTER)
    if i < len(steps) - 1:
        text(s, "→", x + 1.62, 2.86, 0.35, 0.35, 20, COLORS["muted"], True, align=PP_ALIGN.CENTER)
text(s, "Ao recarregar, o Firestore devolve o estado persistido.", 2.0, 4.8, 9.3, 0.6, 21, COLORS["muted"], align=PP_ALIGN.CENTER)

# 7
s = base("Organização do projeto", "estrutura", 7)
code = """src/\n  domain.js     regras puras\n  firebase.js   conexão\n  main.js       fluxo da aplicação\n  styles.css    responsividade\n  ui.js         cartões seguros\n\ntests/          domínio, UI e regras\nfirestore.rules autorização\nfirebase.json   emuladores e Hosting"""
rect(s, 0.85, 1.6, 5.2, 4.9, COLORS["dark"], True)
text(s, code, 1.2, 1.95, 4.5, 4.25, 17, RGBColor(224, 229, 245), False, "DejaVu Sans Mono")
bullets(s, [
    "Separar regra de negócio facilita testar",
    "UI usa textContent para renderizar textos",
    "Configuração local fica fora do Git",
    "Deploy usa somente a pasta dist",
], 6.7, 1.85, 5.2, 4.4, 20)

# 8
s = base("Criar o projeto no Firebase", "configuração", 8)
for i, (title_value, body) in enumerate([
    ("1. Projeto", "Defina nome e identificador únicos."),
    ("2. App Web", "Registre a aplicação no painel."),
    ("3. Authentication", "Ative E-mail/senha."),
    ("4. Firestore", "Crie em modo de produção."),
]):
    x = 0.85 + (i % 2) * 6.0
    y = 1.75 + (i // 2) * 2.15
    card(s, title_value, body, x, y, 5.45, 1.65, [COLORS["orange"], COLORS["blue"], COLORS["purple"], COLORS["green"]][i])
text(s, "Região usada no exemplo: southamerica-east1", 0.95, 6.2, 5.5, 0.35, 13, COLORS["muted"])

# 9
s = base("Configuração web e variáveis", "ambiente", 9)
rect(s, 0.85, 1.65, 7.0, 4.9, COLORS["dark"], True)
env = """VITE_FIREBASE_API_KEY=...\nVITE_FIREBASE_AUTH_DOMAIN=...\nVITE_FIREBASE_PROJECT_ID=...\nVITE_FIREBASE_STORAGE_BUCKET=...\nVITE_FIREBASE_MESSAGING_SENDER_ID=...\nVITE_FIREBASE_APP_ID=..."""
text(s, env, 1.2, 2.05, 6.25, 3.6, 16, RGBColor(225, 230, 245), False, "DejaVu Sans Mono")
card(s, "Não publique", ".env.local, contas de serviço, tokens ou chaves administrativas.", 8.3, 1.75, 4.1, 1.8, COLORS["orange"])
card(s, "Lembrete", "Configuração web identifica o projeto. Regras e autenticação protegem os dados.", 8.3, 3.85, 4.1, 2.15, COLORS["green"])

# 10
s = base("Autenticação por e-mail e senha", "firebase auth", 10)
functions = [
    ("createUserWithEmailAndPassword", "criar conta"),
    ("signInWithEmailAndPassword", "entrar"),
    ("sendPasswordResetEmail", "recuperar senha"),
    ("signOut", "encerrar sessão"),
]
for i, (fn, action) in enumerate(functions):
    y = 1.6 + i * 1.15
    rect(s, 0.85, y, 7.35, 0.85, COLORS["white"], True, COLORS["border"])
    text(s, fn, 1.15, y + 0.2, 4.8, 0.35, 15, COLORS["purple"], True, "DejaVu Sans Mono")
    text(s, action, 6.15, y + 0.22, 1.55, 0.3, 13, COLORS["muted"], align=PP_ALIGN.RIGHT)
card(s, "Observador de sessão", "onAuthStateChanged decide se a tela mostra o acesso ou o quadro.", 8.65, 2.2, 3.75, 2.2, COLORS["blue"])

# 11
s = base("Modelo de dados", "cloud firestore", 11)
rect(s, 0.9, 1.65, 5.1, 4.75, COLORS["dark"], True)
text(s, "users/{uid}/notes/{noteId}", 1.25, 2.0, 4.4, 0.6, 19, RGBColor(167, 153, 255), True, "DejaVu Sans Mono", align=PP_ALIGN.CENTER)
fields = "title\ncontent\nstatus\norder\nuserId\ncreatedAt\nupdatedAt"
text(s, fields, 1.65, 2.95, 3.5, 2.8, 17, RGBColor(225, 230, 245), False, "DejaVu Sans Mono", align=PP_ALIGN.CENTER)
card(s, "Por que usar o UID no caminho?", "Organiza os documentos por proprietário e simplifica consultas e regras.", 6.55, 1.75, 5.75, 1.8, COLORS["purple"])
card(s, "Por que repetir userId?", "Permite validar o proprietário dentro do documento e detectar alterações indevidas.", 6.55, 3.85, 5.75, 1.8, COLORS["green"])

# 12
s = base("CRUD das notas", "operações", 12)
ops = [
    ("CREATE", "addDoc", COLORS["orange"]),
    ("READ", "onSnapshot", COLORS["blue"]),
    ("UPDATE", "updateDoc", COLORS["purple"]),
    ("DELETE", "deleteDoc", COLORS["green"]),
]
for i, (label, fn, color) in enumerate(ops):
    x = 0.75 + i * 3.15
    rect(s, x, 2.0, 2.7, 2.8, COLORS["white"], True, COLORS["border"])
    pill(s, label, x + 0.45, 2.35, 1.8, color)
    text(s, fn, x + 0.25, 3.35, 2.2, 0.5, 16, COLORS["ink"], True, "DejaVu Sans Mono", align=PP_ALIGN.CENTER)
text(s, "Toda operação usa o caminho do usuário autenticado.", 2.0, 5.55, 9.4, 0.55, 22, COLORS["purple"], True, align=PP_ALIGN.CENTER)

# 13
s = base("Atualização em tempo real", "onSnapshot", 13)
labels = [("Firestore", COLORS["orange"]), ("Snapshot", COLORS["blue"]), ("Agrupar", COLORS["purple"]), ("Renderizar", COLORS["green"])]
for i, (label, color) in enumerate(labels):
    x = 0.85 + i * 3.05
    rect(s, x, 2.45, 2.35, 1.25, COLORS["white"], True, color)
    text(s, label, x, 2.82, 2.35, 0.35, 17, color, True, align=PP_ALIGN.CENTER)
    if i < 3:
        text(s, "→", x + 2.45, 2.82, 0.4, 0.35, 22, COLORS["muted"], True, align=PP_ALIGN.CENTER)
text(s, "Uma alteração em outra janela aparece sem recarregar a página.", 1.2, 4.65, 10.9, 0.6, 22, COLORS["ink"], True, align=PP_ALIGN.CENTER)

# 14
s = base("As três colunas do quadro", "kanban", 14)
for i, (label, value, color) in enumerate([
    ("Pendente", "pendente", COLORS["orange"]),
    ("Desenvolvimento", "desenvolvimento", COLORS["blue"]),
    ("Concluído", "concluido", COLORS["green"]),
]):
    x = 0.75 + i * 4.2
    rect(s, x, 1.8, 3.75, 3.8, RGBColor(238, 241, 250), True, COLORS["border"])
    pill(s, label.upper(), x + 0.6, 2.2, 2.55, color)
    text(s, value, x + 0.35, 3.35, 3.05, 0.45, 16, COLORS["ink"], True, "DejaVu Sans Mono", align=PP_ALIGN.CENTER)
    text(s, "groupNotesByStatus", x + 0.35, 4.35, 3.05, 0.35, 13, COLORS["muted"], align=PP_ALIGN.CENTER)

# 15
s = base("Arrastar e soltar", "interação", 15)
bullets(s, [
    "dragstart guarda o ID em dataTransfer",
    "dragover libera a área de destino",
    "drop identifica nota e nova coluna",
    "updateDoc persiste status e ordem",
    "onSnapshot redesenha o quadro",
], 0.95, 1.7, 6.4, 4.8, 19)
rect(s, 8.05, 2.05, 3.6, 1.1, COLORS["orange"], True)
text(s, "PENDENTE", 8.05, 2.4, 3.6, 0.3, 17, COLORS["white"], True, align=PP_ALIGN.CENTER)
text(s, "↓ arrastar", 8.05, 3.4, 3.6, 0.4, 17, COLORS["muted"], True, align=PP_ALIGN.CENTER)
rect(s, 8.05, 4.0, 3.6, 1.1, COLORS["blue"], True)
text(s, "DESENVOLVIMENTO", 8.05, 4.35, 3.6, 0.3, 15, COLORS["white"], True, align=PP_ALIGN.CENTER)

# 16
s = base("Acessibilidade não é extra", "interface", 16)
items = [
    ("Teclado", "foco visível e botões de movimento"),
    ("Leitura", "HTML semântico e aria-live"),
    ("Mobilidade", "setas substituem o arraste"),
    ("Visão", "contraste e temas claro/escuro"),
    ("Movimento", "respeito a reduced-motion"),
    ("Celular", "colunas horizontais navegáveis"),
]
for i, (title_value, body) in enumerate(items):
    x = 0.8 + (i % 3) * 4.15
    y = 1.65 + (i // 3) * 2.25
    card(s, title_value, body, x, y, 3.75, 1.75, [COLORS["purple"], COLORS["blue"], COLORS["green"]][i % 3])

# 17
s = base("Regras: a verdadeira proteção", "segurança", 17, dark=True)
rule = """match /users/{userId}/notes/{noteId} {\n  allow read: if ownsUserSpace(userId);\n  allow create: if ownsUserSpace(userId)\n    && validNote(request.resource.data, userId);\n  allow update: if ownsUserSpace(userId)\n    && resource.data.userId == userId\n    && validNote(request.resource.data, userId);\n  allow delete: if ownsUserSpace(userId)\n    && resource.data.userId == userId;\n}"""
rect(s, 0.8, 1.6, 7.6, 4.95, RGBColor(27, 32, 48), True, RGBColor(64, 72, 96))
text(s, rule, 1.15, 1.85, 6.9, 4.35, 13, RGBColor(226, 231, 246), False, "DejaVu Sans Mono")
bullets(s, [
    "UID deve coincidir",
    "campos extras são recusados",
    "tamanhos são limitados",
    "status precisa ser válido",
    "todo outro caminho é negado",
], 8.85, 1.85, 3.7, 4.3, 17, COLORS["white"])

# 18
s = base("Testes das regras", "emulador", 18)
scenarios = [
    ("Proprietário", "cria, lê e atualiza", COLORS["green"]),
    ("Intruso", "não lê nem grava", COLORS["orange"]),
    ("Visitante", "não acessa", COLORS["purple"]),
]
for i, (title_value, body, color) in enumerate(scenarios):
    card(s, title_value, body, 0.85 + i * 4.15, 1.9, 3.75, 2.15, color)
text(s, "6 testes verificam autorização e validação server-side.", 1.25, 4.8, 10.8, 0.6, 22, COLORS["ink"], True, align=PP_ALIGN.CENTER)
text(s, "npm run test:rules", 4.4, 5.65, 4.5, 0.45, 18, COLORS["purple"], True, "DejaVu Sans Mono", align=PP_ALIGN.CENTER)

# 19
s = base("Testes de domínio e interface", "tdd", 19)
card(s, "Domínio", "validação, criação, agrupamento e estados adjacentes", 0.9, 1.8, 5.55, 2.25, COLORS["purple"])
card(s, "Interface", "cartão, ações e movimentos impossíveis desabilitados", 6.85, 1.8, 5.55, 2.25, COLORS["blue"])
text(s, "10 testes rápidos com Vitest + JSDOM", 2.3, 4.8, 8.7, 0.55, 23, COLORS["ink"], True, align=PP_ALIGN.CENTER)
text(s, "RED → GREEN → REFACTOR", 4.1, 5.7, 5.1, 0.45, 18, COLORS["green"], True, align=PP_ALIGN.CENTER)

# 20
s = base("Desenvolver sem depender da internet", "emuladores", 20)
rect(s, 0.85, 1.7, 11.65, 1.0, COLORS["dark"], True)
text(s, "firebase emulators:start --only auth,firestore", 1.15, 2.02, 11.0, 0.35, 18, RGBColor(225, 230, 245), True, "DejaVu Sans Mono", align=PP_ALIGN.CENTER)
card(s, "Authentication", "porta 9099", 1.25, 3.35, 3.25, 1.7, COLORS["orange"])
card(s, "Firestore", "porta 8080", 5.05, 3.35, 3.25, 1.7, COLORS["blue"])
card(s, "Emulator UI", "porta 4000", 8.85, 3.35, 3.25, 1.7, COLORS["green"])

# 21
s = base("Build e deploy", "produção", 21)
commands = [
    "npm test",
    "npm run test:rules",
    "npm run build",
    "firebase deploy --only firestore,hosting",
]
for i, command in enumerate(commands):
    y = 1.55 + i * 1.1
    rect(s, 0.9, y, 7.7, 0.8, COLORS["dark"], True)
    text(s, command, 1.2, y + 0.2, 7.1, 0.35, 15, RGBColor(225, 230, 245), False, "DejaVu Sans Mono")
card(s, "Publicado", "https://notas-kanban-aula.web.app", 9.0, 2.15, 3.25, 2.15, COLORS["green"])
text(s, "Sempre confirme o projeto antes de publicar.", 8.9, 5.15, 3.5, 0.75, 17, COLORS["orange"], True, align=PP_ALIGN.CENTER)

# 22
s = base("Checklist da demonstração", "qa", 22)
bullets(s, [
    "Criar uma conta e entrar",
    "Adicionar, editar e excluir nota",
    "Mover por botão e por arraste",
    "Recarregar e confirmar persistência",
    "Entrar com duas contas e testar isolamento",
    "Verificar celular e tema escuro",
], 0.95, 1.65, 5.8, 4.7, 20)
rect(s, 7.35, 1.8, 4.75, 3.95, COLORS["white"], True, COLORS["border"])
text(s, "Demonstre o valor,\nnão apenas o código.", 7.8, 2.55, 3.85, 1.25, 28, COLORS["purple"], True, align=PP_ALIGN.CENTER)
text(s, "Explique uma decisão de segurança e um teste.", 7.9, 4.35, 3.65, 0.8, 16, COLORS["muted"], align=PP_ALIGN.CENTER)

# 23
s = base("Desafios para evoluir", "próximos passos", 23)
challenges = ["Busca", "Prioridade", "Data limite", "Etiquetas", "Arquivamento", "PWA"]
for i, label in enumerate(challenges):
    x = 0.85 + (i % 3) * 4.15
    y = 1.7 + (i // 3) * 2.15
    rect(s, x, y, 3.75, 1.55, [COLORS["purple"], COLORS["blue"], COLORS["green"]][i % 3], True)
    text(s, label, x, y + 0.48, 3.75, 0.4, 21, COLORS["white"], True, align=PP_ALIGN.CENTER)
text(s, "Antes de codificar: requisito → modelo → regra → teste → interface", 1.0, 6.0, 11.3, 0.45, 17, COLORS["muted"], True, align=PP_ALIGN.CENTER)

# 24
s = prs.slides.add_slide(blank)
rect(s, 0, 0, 13.333, 7.5, COLORS["purple"])
text(s, "Você construiu\numa aplicação completa.", 1.0, 1.25, 7.2, 1.8, 38, COLORS["white"], True)
bullets(s, [
    "Identidade com Authentication",
    "Persistência com Firestore",
    "Segurança com regras",
    "Qualidade com testes",
    "Publicação com Hosting",
], 1.0, 3.4, 5.4, 2.4, 18, COLORS["white"])
rect(s, 8.25, 1.35, 3.9, 3.9, COLORS["white"], True)
text(s, "NK", 8.25, 2.05, 3.9, 1.25, 52, COLORS["purple"], True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
text(s, "NOTAS KANBAN", 8.25, 3.65, 3.9, 0.4, 16, COLORS["ink"], True, align=PP_ALIGN.CENTER)
text(s, "Agora replique, explique e evolua.", 7.85, 5.85, 4.7, 0.55, 20, COLORS["white"], True, align=PP_ALIGN.CENTER)

# Metadata
prs.core_properties.title = "Notas Kanban com Firebase — do zero ao deploy"
prs.core_properties.subject = "Projeto de referência para alunos de Desenvolvimento Web"
prs.core_properties.author = "Luzardo"
prs.core_properties.keywords = "Firebase, Firestore, Authentication, Kanban, JavaScript, SENAC"
prs.save(str(OUT))
print(OUT)
