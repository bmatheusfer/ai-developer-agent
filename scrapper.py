import requests
from bs4 import BeautifulSoup

def get_text_from_url(url):
    # faz a solicitação http para a url
    response = requests.get(url)

    # verifica se a solicitação foi bem sucedida
    if response.status_code == 200:
        # analisa o conteudo html da pagina
        soup = BeautifulSoup(response.content, "html.parser")

        # remove scripts e styles do conteudo
        for script_or_style in soup(["scripts", "style"]):
            script_or_style.decompose()

        # obtem texto puro da pagina
        text = soup.get_text()

        # remove espaços em branco excessivo
        lines = (lines.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = "\n".join(chunk for chunk in chunks if chunk)

        return text
    else:
        return f"Erro ao acessar a página: {response.status_code}"