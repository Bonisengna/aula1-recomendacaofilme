import requests
from deep_translator import GoogleTranslator

translator = GoogleTranslator(source='en', target='pt')

# Sua API Key do OMDB
API_KEY = "4d08246b"

while True:
    filme = input("\nDigite o nome do filme (ou 'sair' para encerrar): ").strip()
    if filme.lower() == "sair":
        print("Programa encerrado. Até mais!")
        break

    url = f"http://www.omdbapi.com/?t={filme}&apikey={API_KEY}"
    resposta = requests.get(url)

    if resposta.status_code == 200:
        dados = resposta.json()
        if dados.get("Response") == "True":
            # Traduz o enredo
            enredo_original = dados.get("Plot", "")
            traducao = translator.translate(enredo_original)

            print("\n=== Informações do Filme ===")
            print(f"Título: {dados.get('Title')}")
            print(f"Ano: {dados.get('Year')}")
            print(f"Duração: {dados.get('Runtime')}")
            print(f"Classificação indicativa: {dados.get('Rated')}")
            print(f"Data de lançamento: {dados.get('Released')}")
            print(f"Gênero: {dados.get('Genre')}")
            print(f"Diretor: {dados.get('Director')}")
            print(f"Roteirista: {dados.get('Writer')}")
            print(f"Atores: {dados.get('Actors')}")
            print(f"Línguas: {dados.get('Language')}")
            print(f"País: {dados.get('Country')}")
            print(f"Prêmios: {dados.get('Awards')}")
            print(f"Nota IMDB: {dados.get('imdbRating')}")
            print("Outras avaliações:")
            for rating in dados.get("Ratings", []):
                print(f"  - {rating['Source']}: {rating['Value']}")
            print("\nEnredo (original):", enredo_original)
            print("Enredo (traduzido):", traducao)
        else:
            print("Filme não encontrado!")
    else:
        print(f"Erro na requisição: {resposta.status_code}")
