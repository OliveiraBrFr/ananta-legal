# -*- coding: utf-8 -*-
"""Gera o site estático ananta-legal (GitHub Pages) a partir de docs/legal."""
import os
import markdown

SRC = r"c:\Projetos Antigravity\App - Ananta\docs\legal"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ananta-legal")
os.makedirs(OUT, exist_ok=True)

LANGS = ["pt", "en", "fr", "es"]
LANG_NAMES = {"pt": "Português", "en": "English", "fr": "Français", "es": "Español"}

DOC_TITLES = {
    "privacy": {"pt": "Política de Privacidade", "en": "Privacy Policy",
                "fr": "Politique de Confidentialité", "es": "Política de Privacidad"},
    "terms": {"pt": "Termos de Uso", "en": "Terms of Use",
              "fr": "Conditions Générales d'Utilisation", "es": "Términos y Condiciones"},
    "delete-account": {"pt": "Exclusão de Conta", "en": "Account Deletion",
                       "fr": "Suppression de Compte", "es": "Eliminación de Cuenta"},
}

CSS = """
:root { color-scheme: light dark; }
* { box-sizing: border-box; }
body {
  margin: 0; padding: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  line-height: 1.65; font-size: 16px;
  background: #fafafa; color: #1c1c22;
}
@media (prefers-color-scheme: dark) {
  body { background: #131318; color: #e8e8ee; }
  a { color: #9b8cff; }
  .lang-bar a { background: #24242e; }
  table th, table td { border-color: #3a3a46; }
  table th { background: #1e1e26; }
  blockquote { border-left-color: #4a4a58; background: #1c1c24; }
  hr { border-color: #2c2c36; }
  .footer { color: #8a8a96; }
}
main { max-width: 760px; margin: 0 auto; padding: 24px 20px 64px; }
a { color: #5b4bd6; }
h1 { font-size: 1.7em; line-height: 1.25; margin-top: 0.4em; }
h2 { font-size: 1.25em; margin-top: 2em; }
h3 { font-size: 1.05em; margin-top: 1.5em; }
blockquote { margin: 1em 0; padding: 0.6em 1em; border-left: 4px solid #c9c2f5; background: #f1effc; border-radius: 6px; }
hr { border: none; border-top: 1px solid #e2e2ea; margin: 2em 0; }
table { border-collapse: collapse; width: 100%; font-size: 0.9em; display: block; overflow-x: auto; }
table th, table td { border: 1px solid #d8d8e2; padding: 8px 10px; text-align: left; vertical-align: top; }
table th { background: #efeff5; }
.lang-bar { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 20px; }
.lang-bar a { padding: 5px 12px; border-radius: 999px; background: #ececf4; text-decoration: none; font-size: 0.85em; font-weight: 600; }
.lang-bar a.active { background: #5b4bd6; color: #fff; }
.footer { margin-top: 48px; font-size: 0.82em; color: #6a6a76; }
"""

PAGE = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Ananta</title>
<style>{css}</style>
</head>
<body>
<main>
<nav class="lang-bar">{langbar}</nav>
{body}
<div class="footer">Ananta · admin.ananta.app@gmail.com · <a href="index.html">ananta-legal</a></div>
</main>
</body>
</html>
"""


def lang_bar(doc, active):
    parts = []
    for l in LANGS:
        cls = ' class="active"' if l == active else ""
        parts.append(f'<a href="{doc}-{l}.html"{cls}>{LANG_NAMES[l]}</a>')
    return "".join(parts)


def render(doc, lang, md_text):
    body = markdown.markdown(md_text, extensions=["tables"])
    html = PAGE.format(lang=lang, title=DOC_TITLES[doc][lang], css=CSS,
                       langbar=lang_bar(doc, lang), body=body)
    path = os.path.join(OUT, f"{doc}-{lang}.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", path)


# ── Privacy + Terms a partir dos MDs canônicos ──────────────────────────────
SRC_NAMES = {"privacy": "privacy-policy-{lang}.md", "terms": "terms-of-use-{lang}.md"}
for doc, pattern in SRC_NAMES.items():
    for lang in LANGS:
        with open(os.path.join(SRC, pattern.format(lang=lang)), encoding="utf-8") as f:
            render(doc, lang, f.read())

# ── Páginas de exclusão de conta (exigência Google Play · Data Safety) ──────
DELETE_MD = {
"pt": """# Exclusão de Conta — Ananta

Esta página explica como excluir sua conta do aplicativo **Ananta** (desenvolvido por Felipe Oliveira) e todos os dados associados a ela.

## Como excluir sua conta pelo aplicativo (recomendado)

1. Abra o app **Ananta**
2. Vá em **Configurações → Conta**
3. Toque em **Excluir minha conta**
4. Confirme digitando a palavra solicitada

A exclusão é **imediata e irreversível**.

## Como solicitar a exclusão sem acesso ao aplicativo

Se você não consegue mais acessar o app (aparelho perdido, app desinstalado, etc.), envie um email para:

**admin.ananta.app@gmail.com**

com o assunto **"Exclusão de conta"**, a partir do endereço de email cadastrado na conta. Podemos solicitar comprovação de identidade em caso de dúvida razoável. Processamos a solicitação em até **30 dias** (RGPD, art. 12).

## O que é excluído

- Sua conta de autenticação (email/login)
- Todos os registros de saúde: refeições, treinos, sono, métricas corporais e bioimpedância
- Histórico de conversas com a IA
- Fotos enviadas
- Configurações e preferências

## O que é conservado temporariamente

| Dados | Prazo | Motivo |
|---|---|---|
| Cópias em backup | Até 30 dias | Rotina de backup do banco de dados |
| Logs de consentimento | 5 anos | Obrigação legal de prova (CNIL/RGPD) |
| Logs de faturamento de IA | 5 anos | Obrigação contábil francesa |

Detalhes completos na [Política de Privacidade](privacy-pt.html), seção 7.3.
""",
"en": """# Account Deletion — Ananta

This page explains how to delete your **Ananta** app account (developed by Felipe Oliveira) and all data associated with it.

## How to delete your account in the app (recommended)

1. Open the **Ananta** app
2. Go to **Settings → Account**
3. Tap **Delete my account**
4. Confirm by typing the requested word

Deletion is **immediate and irreversible**.

## How to request deletion without access to the app

If you can no longer access the app (lost device, app uninstalled, etc.), send an email to:

**admin.ananta.app@gmail.com**

with the subject **"Account deletion"**, from the email address registered to the account. We may request proof of identity in case of reasonable doubt. Requests are processed within **30 days** (GDPR, art. 12).

## What is deleted

- Your authentication account (email/login)
- All health records: meals, workouts, sleep, body metrics and bioimpedance
- AI chat history
- Uploaded photos
- Settings and preferences

## What is temporarily retained

| Data | Period | Reason |
|---|---|---|
| Backup copies | Up to 30 days | Database backup routine |
| Consent logs | 5 years | Legal proof obligation (CNIL/GDPR) |
| AI billing logs | 5 years | French accounting obligation |

Full details in the [Privacy Policy](privacy-en.html), section 7.3.
""",
"fr": """# Suppression de Compte — Ananta

Cette page explique comment supprimer votre compte de l'application **Ananta** (développée par Felipe Oliveira) ainsi que toutes les données associées.

## Supprimer votre compte depuis l'application (recommandé)

1. Ouvrez l'application **Ananta**
2. Allez dans **Paramètres → Compte**
3. Appuyez sur **Supprimer mon compte**
4. Confirmez en saisissant le mot demandé

La suppression est **immédiate et irréversible**.

## Demander la suppression sans accès à l'application

Si vous ne pouvez plus accéder à l'application (appareil perdu, application désinstallée, etc.), envoyez un email à :

**admin.ananta.app@gmail.com**

avec l'objet **« Suppression de compte »**, depuis l'adresse email associée au compte. Nous pouvons demander une preuve d'identité en cas de doute raisonnable. La demande est traitée sous **30 jours** (RGPD, art. 12).

## Ce qui est supprimé

- Votre compte d'authentification (email/identifiant)
- Tous les enregistrements de santé : repas, entraînements, sommeil, mesures corporelles et bio-impédance
- Historique des conversations avec l'IA
- Photos envoyées
- Paramètres et préférences

## Ce qui est conservé temporairement

| Données | Durée | Motif |
|---|---|---|
| Copies de sauvegarde | Jusqu'à 30 jours | Routine de sauvegarde de la base de données |
| Journaux de consentement | 5 ans | Obligation légale de preuve (CNIL/RGPD) |
| Journaux de facturation IA | 5 ans | Obligation comptable française |

Détails complets dans la [Politique de Confidentialité](privacy-fr.html), section 7.3.
""",
"es": """# Eliminación de Cuenta — Ananta

Esta página explica cómo eliminar tu cuenta de la aplicación **Ananta** (desarrollada por Felipe Oliveira) y todos los datos asociados a ella.

## Cómo eliminar tu cuenta desde la aplicación (recomendado)

1. Abre la app **Ananta**
2. Ve a **Ajustes → Cuenta**
3. Pulsa **Eliminar mi cuenta**
4. Confirma escribiendo la palabra solicitada

La eliminación es **inmediata e irreversible**.

## Cómo solicitar la eliminación sin acceso a la aplicación

Si ya no puedes acceder a la app (dispositivo perdido, app desinstalada, etc.), envía un correo a:

**admin.ananta.app@gmail.com**

con el asunto **"Eliminación de cuenta"**, desde la dirección de correo registrada en la cuenta. Podemos solicitar una prueba de identidad en caso de duda razonable. La solicitud se procesa en un plazo de **30 días** (RGPD, art. 12).

## Qué se elimina

- Tu cuenta de autenticación (correo/inicio de sesión)
- Todos los registros de salud: comidas, entrenamientos, sueño, métricas corporales y bioimpedancia
- Historial de conversaciones con la IA
- Fotos subidas
- Ajustes y preferencias

## Qué se conserva temporalmente

| Datos | Plazo | Motivo |
|---|---|---|
| Copias de seguridad | Hasta 30 días | Rutina de backup de la base de datos |
| Registros de consentimiento | 5 años | Obligación legal de prueba (CNIL/RGPD) |
| Registros de facturación de IA | 5 años | Obligación contable francesa |

Detalles completos en la [Política de Privacidad](privacy-es.html), sección 7.3.
""",
}
for lang in LANGS:
    render("delete-account", lang, DELETE_MD[lang])

# ── Hubs com redirect por idioma do navegador + fallback de links ───────────
HUB = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_en} — Ananta</title>
<style>{css}</style>
<script>
  var supported = ["pt", "en", "fr", "es"];
  var lang = (navigator.language || "en").slice(0, 2).toLowerCase();
  if (supported.indexOf(lang) === -1) lang = "en";
  location.replace("{doc}-" + lang + ".html");
</script>
</head>
<body>
<main>
<h1>{title_en} — Ananta</h1>
<nav class="lang-bar">{langbar}</nav>
</main>
</body>
</html>
"""
for doc in DOC_TITLES:
    path = os.path.join(OUT, f"{doc}.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(HUB.format(doc=doc, title_en=DOC_TITLES[doc]["en"], css=CSS,
                           langbar=lang_bar(doc, "en").replace(' class="active"', "")))
    print("wrote", path)

# ── Landing ─────────────────────────────────────────────────────────────────
rows = []
for doc in DOC_TITLES:
    links = " · ".join(f'<a href="{doc}-{l}.html">{LANG_NAMES[l]}</a>' for l in LANGS)
    rows.append(f"<h2>{DOC_TITLES[doc]['en']}</h2><p>{links}</p>")
index = PAGE.format(lang="en", title="Legal", css=CSS, langbar="",
                    body="<h1>Ananta — Legal</h1><p>Official legal documents for the "
                         "Ananta mobile app (health &amp; wellness).</p>" + "".join(rows))
with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
    f.write(index)
print("wrote index.html")
