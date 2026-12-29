# EcoPads

Site desenvolvido para o projeto EcoPads, focado em sustentabilidade ambiental e no combate à pobreza menstrual por meio da confecção de absorventes ecológicos e acessíveis. O projeto foi inspirado na pesquisa *"SustainPads: Absorventes Sustentáveis e acessíveis a partir de subprodutos industriais"*, de Laura Drebes e Camily Pereira (IFRS).

## Estrutura

A aplicação funciona em página única e alterna entre três seções via JavaScript:

- **Sobre:** apresentação da proposta, impacto ambiental dos absorventes descartáveis, combate à pobreza menstrual e créditos da equipe.
- **Construção:** passo a passo ilustrado de como fazer um absorvente ecológico (molde em papel grosso, corte do algodão, costura das camadas, acabamento das abas e fixação com botão).
- **Contato:** formulário com envio via `POST` e proteção CSRF do Django.

## Tecnologias

- Python / Django (templates, arquivos estáticos e proteção CSRF)
- HTML5, CSS3 e JavaScript puro
- Bootstrap 5.3.2
- Font Awesome 5.15.3

## Como rodar localmente

```bash
git clone [https://github.com/dogdacuberta/NOME-DO-REPOSITORIO.git](https://github.com/dogdacuberta/NOME-DO-REPOSITORIO.git)
cd NOME-DO-REPOSITORIO
python -m venv venv
source venv/bin/activate  # no Windows: venv\Scripts\activate
pip install django
python manage.py runserver
