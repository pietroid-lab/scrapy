BOT_NAME = "pokemon_scraper"

SPIDER_MODULES = ["pokemon_scraper.spiders"]
NEWSPIDER_MODULE = "pokemon_scraper.spiders"

ROBOTSTXT_OBEY = True

ITEM_PIPELINES = {
    "pokemon_scraper.pipelines.CleanJsonPipeline": 300,
}
