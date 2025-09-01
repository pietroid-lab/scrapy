Pokémon Scraper & MongoDB Loader

Este projeto coleta informações da Pokédex do PokemonDB
 usando Scrapy, limpa os dados com pandas e salva no MongoDB.

Estrutura do Projeto
pokemon_scraper/
│── scrapy.cfg
│── pokemon_scraper/
│   ├── __init__.py
│   ├── items.py
│   ├── pipelines.py
│   ├── settings.py
│   └── spiders/
│       ├── __init__.py
│       └── pokedex_spider.py
│── pokemons.json          # gerado pelo Scrapy
│── save_to_mongo.py       # script para enviar ao MongoDB

Pré-requisitos

Python 3.10+

MongoDB Atlas ou local

Dependências:

pip install scrapy pandas pymongo

Passo 1 — Rodar o Spider

No terminal, dentro da pasta do projeto:

scrapy crawl pokedex -O pokemons.json


Isso vai gerar o arquivo pokemons.json com os Pokémons coletados e limpos pelo pipeline do Scrapy.

Passo 2 — Configurar o MongoDB

No save_to_mongo.py, configure sua URI e informações do banco:

mongo_uri = "mongodb+srv://USUARIO:SENHA@CLUSTER.mongodb.net/pokemon-data?retryWrites=true&w=majority"
db_name = "pokemon-data"
collection_name = "pokedex"


Se a senha tiver caracteres especiais (@, %, #), use URL encoding:

import urllib.parse
urllib.parse.quote("S@enha#123")

Passo 3 — Inserir os dados no MongoDB

Rode o script:

python save_to_mongo.py


Cada Pokémon do JSON será inserido como um documento na coleção pokedex.

Passo 4 — Verificar no MongoDB

Conecte-se ao MongoDB Atlas ou local e confira:

mongosh
use pokemon-data
db.pokedex.findOne()