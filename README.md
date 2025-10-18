Projeto de Automação com Pytest e Selenium

Padrão de Projeto Utilizado: Page Object Model (POM)

O padrão Page Object Model organiza o código criando uma classe para cada página da aplicação web. Cada classe encapsula os elementos e ações daquela página, facilitando a manutenção, a legibilidade e o reaproveitamento do código.

Como funciona o POM:
- Cada página da aplicação possui uma classe correspondente.
- Essa classe contém os elementos (locators) e os métodos para interagir com esses elementos.
- Os testes interagem apenas com essas classes, mantendo o código do teste limpo e desacoplado da estrutura da página.

Exemplo:
- `LoginPage` contém campos e métodos para interagir com a página de login.
- `HomePage` para ações na página principal.
- `CarPage` para o carrinho de compras.


## Como instalar

1. Certifique-se que você tem o Python instalado.

2. Clone o projeto:
```bash
git clone <URL_DO_REPOSITORIO>
cd nome-do-projeto
Crie e ative um ambiente virtual (recomendado):

No Linux/macOS:

bash

python3 -m venv .venv
source .venv/bin/activate
No Windows:

powershell

python -m venv .venv
.\.venv\Scripts\activate
Instale as dependências necessárias (pytest, selenium, webdriver-manager):

bash

pip install -U pytest selenium webdriver-manager
Como executar os testes
No terminal, estando na pasta raiz do projeto, execute:

bash

pytest tests/
Este comando irá rodar todos os testes encontrados na pasta tests.

Sobre o projeto
Este projeto utiliza o site Sauce Demo, que é uma aplicação web criada especificamente para estudos e testes de automação.

Os testes automatizados foram estruturados utilizando o padrão Page Object Model para manter o código organizado e fácil de manter.

Documentação
Pytest (ferramenta de testes utilizada):
https://docs.pytest.org/en/stable/getting-started.html

Selenium (ferramenta de automação do navegador):
https://www.selenium.dev/documentation/

Webdriver Manager (gerenciamento automático do driver do navegador):
https://pypi.org/project/webdriver-manager/

Logs e relatórios
Os logs dos testes aparecerão diretamente no console após a execução.

Para gerar relatórios mais detalhados, você pode integrar plugins pytest como pytest-html.

Exemplo para gerar relatório HTML:

bash

pytest --html=report.html# trabalhofinal
