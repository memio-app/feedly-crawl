import scrapy

from feedly.items import FeedlyDetail

from feedly.spiders.base_feedly_spider import BaseFeedlySpider
import json


# scrapy crawl english_feedly
class PortugueseFeedlySpider(BaseFeedlySpider):
    name = "portuguese_feedly"
    allowed_domains = ['api.feedly.com']
    category = ["tech", "marketing", "design", "business",
                "food", "news", "fashion", "startups",
                "photography", "gaming", "baking", "diy",
                "beauty",
                "comics", "cars", "culture", "seo", ]

    async def start(self):
        base_url = "https://api.feedly.com/v3/recommendations/topics/{{keyword}}?locale=pt"

        for keyword in self.category:
            real_url = base_url.replace("{{keyword}}", keyword)
            yield scrapy.Request(url=real_url, callback=self.parse)

    def parse(self, response):
        # get keyword from response url
        self.parse_response(response)

        feedly_detail = FeedlyDetail()
        feedly_detail['language'] = "portuguese"
        feedly_detail['lang'] = "pt"
        feedly_detail['topics'] = self.category
        feedly_detail['items'] = [dict(item) for item in self.existing_items]

        # save self.existing_items to chinese_feedly_items.json
        with open('./dist/portuguese_feedly_items.json', 'w', encoding='utf-8') as f:
            json.dump(dict(feedly_detail), f, ensure_ascii=False, indent=4)
