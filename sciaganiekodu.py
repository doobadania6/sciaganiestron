from flask import Flask, render_template_string, request, Response
import requests

app = Flask(__name__)

# Prosty szablon HTML wewnątrz kodu (dla ułatwienia)
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Kod Źródłowy Scraper</title>
    <style>
        body { font-family: sans-serif; max-width: 600px; margin: 50px auto; text-align: center; }
        input { width: 80%; padding: 10px; margin-bottom: 10px; }
        button { padding: 10px 20px; background: #007bff; color: white; border: none; cursor: pointer; }
    </style>
</head>
<body>
    <h1>Eksporter Kodu Strony</h1>
    <p>Wpisz adres URL, aby pobrać kod do pliku .txt</p>
    <form method="POST">
        <input type="url" name="url" placeholder="https://przyklad.pl" required>
        <br>
        <button type="submit">Generuj Plik Tekstowy</button>
    </form>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        url = request.form.get('url')
        try:
            # Pobieranie kodu
            headers = {'User-Agent': 'Mozilla/5.0'}
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            
            # Generowanie pliku tekstowego "w locie" do pobrania
            return Response(
                response.text,
                mimetype="text/plain",
                headers={"Content-disposition": "attachment; filename=kod_strony.txt"}
            )
        except Exception as e:
            return f"Błąd: {str(e)}"
    
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    app.run(debug=True)