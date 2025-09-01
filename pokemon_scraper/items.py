import scrapy

class PokemonItem(scrapy.Item):
    number = scrapy.Field()
    url = scrapy.Field()
    name = scrapy.Field()
    evolutions = scrapy.Field()
    height_cm = scrapy.Field()
    weight_kg = scrapy.Field()
    types = scrapy.Field()
    abilities = scrapy.Field()
    effectiveness = scrapy.Field()
