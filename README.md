# NASA Birth Date Discovery 🚀

Descubra qual era a Astronomia Picture of the Day (APOD) da NASA no dia em que você nasceu!

## 🛠️ Tecnologias
- **Backend**: Python + Flask
- **Frontend**: HTML5 + Vanilla JS + Tailwind CSS (via CDN)

## 📁 Estrutura do Projeto
- `backend/`: Contém a lógica de proxy para a API da NASA.
- `index.html`: Página única do frontend (na raiz).

---

## 🚀 Como Iniciar

Siga os passos abaixo em dois terminais diferentes ou sequencialmente.

### 1. Configurar e Iniciar o Backend
Vá para a pasta `backend`, ative o ambiente virtual e inicie o servidor Flask.

No terminal (PowerShell):
```powershell
# Entrar na pasta do backend
cd backend

# Ativar o Ambiente Virtual (venv)
.\venv\Scripts\activate

# Iniciar o servidor
python app.py
```
> **Nota**: O servidor rodará em `http://127.0.0.1:5000`. Mantenha o terminal aberto!

### 2. Iniciar o Frontend
O frontend é uma página simples. Você não precisa de um servidor Node.js (a menos que queira usar a versão em `frontend/` construída com React/Vite).

Para a versão atual:
1. Localize o arquivo `index.html` na pasta raiz do projeto.
2. Clique com o botão direito e selecione **"Abrir com o Navegador"** (Chrome, Edge, etc).

---

## 🔧 Solução de Problemas

### Erro "Failed to fetch" ou "Connection Refused"
- Verifique se o comando `python app.py` ainda está rodando no terminal.
- Certifique-se de que você está usando `http://127.0.0.1:5000` no frontend (já configurado).

### Erro de Certificado SSL
- Se você receber erros de SSL (comum em redes corporativas), o backend já possui uma correção (`verify=False`) para ignorar a verificação de certificados.

---

## 🌟 Créditos
- API: [NASA APOD](https://api.nasa.gov/)
- Criado com ❤️ usando Antigravity.
