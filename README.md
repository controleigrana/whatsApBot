# 📌 WhatsApp Finance Bot

Um bot de **gestão financeira** integrado ao **WhatsApp Cloud API (Meta)** que interpreta mensagens de texto e registra automaticamente as transações no **Supabase**.

---

## 🛠️ **1. Pré-requisitos**

* **Python 3.11+**

  > Verifique a versão instalada:

  ```bash
  py --version
  ```

* **Cloudflared** *(para expor o backend local)*
  Instale via **PowerShell** (Administrador):

  ```bash
  winget install Cloudflare.cloudflared
  ```

* **Conta na Meta Developers**
  Já configurada com **WhatsApp Cloud API**.

* **Arquivo `.env`**
  Já fornecido e configurado, contendo todas as credenciais necessárias.

---

## 🚀 **2. Instalação**

### **2.1. Clonar o repositório**

```bash
git clone <URL_DO_REPO>
cd whatsapp_bot
```

---

### **2.2. Criar ambiente virtual (opcional, mas recomendado)**

```bash
py -m venv .venv
.\.venv\Scripts\activate
```

> Se não quiser usar ambiente virtual, pode pular este passo.

---

### **2.3. Instalar dependências**

```bash
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
```

---

## ⚙️ **3. Configurar variáveis de ambiente**

O arquivo `.env` já vem configurado:

```env
# ── Supabase ──────────────────────────────────────────
SUPABASE_URL=https://ijhidlqzunlrephhxysz.supabase.co
SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
SUPABASE_SERVICE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
TEST_USER_ID=c0864f38-4429-4a25-954e-71e5044f1b01

# ── WhatsApp Cloud API (Meta) ────────────────────────
WHATSAPP_PHONE_NUMBER_ID=717384814799682
WHATSAPP_BUSINESS_ACCOUNT_ID=1985991108838713

# ⚠️ TOKEN TEMPORÁRIO (expira em ~24h)
WHATSAPP_TOKEN=EAANTTcaKwLgBPC0Ms8ozZBMLOCKi5XAV...

# Token usado na verificação do webhook
META_VERIFY_TOKEN=minha-verificacao-secreta
```

> **Importante:** Se o token expirar, gere um novo no painel da Meta em **Getting Started** e substitua no `.env`.

---

## ▶️ **4. Subindo o backend**

### **4.1. Rodar o FastAPI**

```bash
py -m uvicorn main:app --reload --port 8000
```

Acesse a documentação Swagger para verificar as rotas:
[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

> Deve listar:
>
> * `GET /whats/meta/webhook`
> * `POST /whats/meta/webhook`

---

### **4.2. Rodar o Cloudflare Tunnel**

Em outro terminal, execute:

```bash
& "C:\Program Files (x86)\cloudflared\cloudflared.exe" tunnel --url http://127.0.0.1:8000
```

O terminal exibirá uma URL como:

```
https://xxxx-xxxx-xxxx.trycloudflare.com
```

> **Não feche este terminal** enquanto testa o bot.

---

## 🔗 **5. Configurar o Webhook na Meta**

1. Acesse **Meta Developers → WhatsApp → Configuration**.
2. Em **Callback URL**, insira:

   ```
   https://SEU_TUNEL.trycloudflare.com/whats/meta/webhook
   ```
3. Em **Verify Token**, use o mesmo valor de `META_VERIFY_TOKEN` do `.env`.
4. Clique em **Verify & Save**.
5. Ative o campo **messages** no webhook.

---

## 💬 **6. Testando o bot**

1. Em **Getting Started**, adicione seu número de WhatsApp na **allowlist**.
2. Envie uma mensagem para o **Test Phone Number** fornecido pela Meta:

```
gastei 23 no mercado com pix hoje
```

**Resultado esperado:**

* O bot **recebe** a mensagem.
* Interpreta valor, método e data.
* Salva a transação no **Supabase**.
* **Responde automaticamente**:

```
✅ Anotei: R$ 23,00 • Mercado • Pix • 2025-09-04
```

---

## 🗄️ **7. Conferindo os dados no Supabase**

* Entre no [painel do Supabase](https://supabase.com).
* Acesse a tabela `transactions`.
* Confirme se os lançamentos estão corretos.

---

## 🛠️ **8. Problemas comuns**

| Problema                     | Causa provável               | Solução                                |
| ---------------------------- | ---------------------------- | -------------------------------------- |
| **401 ao enviar mensagem**   | Token expirou                | Gere um novo token e atualize o `.env` |
| **403 ao cadastrar webhook** | `META_VERIFY_TOKEN` errado   | Corrija o valor no `.env`              |
| **Bot não responde**         | Número não está na allowlist | Adicione o número no painel da Meta    |
| **Registros incorretos**     | Mensagem sem valor numérico  | Ajuste o texto enviado ou parser       |

---

## 🚧 **Próximos passos**

* Migrar para **token de longa duração**.
* Configurar número próprio no **WhatsApp Business**.
* Publicar o backend (Railway, Render, etc.).
* Implementar controle multiusuário baseado no número do WhatsApp.
