import os
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import urllib3
from deep_translator import GoogleTranslator

# Desativar avisos de requisições inseguras (SSL desativado)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Carregar variáveis de ambiente do arquivo .env
load_dotenv()

app = Flask(__name__)
# Permitir todas as origens (importante para quando o index.html é aberto como arquivo local)
CORS(app, resources={r"/*": {"origins": "*"}}) 

NASA_API_KEY = os.getenv("NASA_API_KEY")
NASA_APOD_URL = "https://api.nasa.gov/planetary/apod"

@app.route('/api/nasa-image', methods=['GET'])
def get_nasa_image():
    date = request.args.get('date')
    
    if not date:
        return jsonify({"error": "A data é obrigatória (formato YYYY-MM-DD)."}), 400
    
    params = {
        "api_key": NASA_API_KEY,
        "date": date
    }
    
    try:
        # verify=False é usado para contornar o erro de certificado SSL
        response = requests.get(NASA_APOD_URL, params=params, verify=False)
        response.raise_for_status()
        data = response.json()

        # Traduzir o título e a descrição para Português
        try:
            translator = GoogleTranslator(source='en', target='pt')
            if 'title' in data:
                data['title_en'] = data['title'] # Guardar original
                data['title'] = translator.translate(data['title'])
            
            if 'explanation' in data:
                data['explanation_en'] = data['explanation'] # Guardar original
                # O translator tem limite de caracteres por bloco, mas para o APOD geralmente cabe
                data['explanation'] = translator.translate(data['explanation'])
        except Exception as e:
            print(f"Erro na tradução: {e}")
            # Se a tradução falhar, enviamos o conteúdo original em inglês

        return jsonify(data)
    except requests.exceptions.HTTPError as e:
        if response.status_code == 400:
            return jsonify({"error": "Data inválida ou fora do intervalo (APOD começou em 1995-06-16)."}), 400
        return jsonify({"error": str(e)}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Usar host='0.0.0.0' permite que o servidor seja acessado via 127.0.0.1 ou pelo IP da rede
    app.run(debug=True, port=5000, host='0.0.0.0')
