import scrapy
from pokemon_scraper.items import PokemonItem

class PokedexSpider(scrapy.Spider):
    name = "pokedex"
    allowed_domains = ["pokemondb.net"]
    start_urls = ["https://pokemondb.net/pokedex/all"]

    def parse(self, response):
        rows = response.css("table#pokedex tbody tr")
        for row in rows:
            item = PokemonItem()
            item["number"] = row.css("td:first-child span.infocard-cell-data::text").get()
            item["name"] = row.css("a.ent-name::text").get()
            item["url"] = response.urljoin(row.css("a.ent-name::attr(href)").get())
            item["types"] = row.css("a.type-icon::text").getall()


            details_url = item["url"]
            yield response.follow(details_url, callback=self.parse_details, meta={"item": item})

    def parse_details(self, response):
        item = response.meta["item"]


        height = response.css("th:contains('Height') + td::text").get()
        weight = response.css("th:contains('Weight') + td::text").get()

        if height:
            item["height_cm"] = height.replace(" m", "").strip()
        if weight:
            item["weight_kg"] = weight.replace(" kg", "").strip()


        abilities = []
        for ab in response.css("th:contains('Abilities') + td a"):
            abilities.append({
                "name": ab.css("::text").get(),
                "url": response.urljoin(ab.attrib.get("href"))
            })
        item["abilities"] = abilities


        evolutions = []
        for evo in response.css(".infocard-list-evo .infocard"):
            evolutions.append({
                "number": evo.css("small::text").get(),
                "name": evo.css("a.ent-name::text").get(),
                "url": response.urljoin(evo.css("a.ent-name::attr(href)").get())
            })
        item["evolutions"] = evolutions

        yield item
