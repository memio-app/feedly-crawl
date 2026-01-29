import scrapy

from feedly.items import FeedlyDetail

from feedly.spiders.base_feedly_spider import BaseFeedlySpider
import json


# scrapy crawl english_feedly
class FrenchFeedlySpider(BaseFeedlySpider):
    name = "french_feedly"
    allowed_domains = ['api.feedly.com']
    category = ["technologie", "design", "decoration", "bd",
                "photographie", "finance", "politique", "actualites",
                "international", "automobile", "mode", "cuisine",
                "cinema",
                ]

    async def start(self):
        base_url = "https://api.feedly.com/v3/recommendations/topics/{{keyword}}?locale=fr"

        for keyword in self.category:
            real_url = base_url.replace("{{keyword}}", keyword)
            yield scrapy.Request(url=real_url, callback=self.parse)

    def parse(self, response):
        # get keyword from response url
        # category = response.url.split("/")[-1].replace("?locale=zh", "")

        self.parse_response(response)

        feedly_detail = FeedlyDetail()
        feedly_detail['language'] = "french"
        feedly_detail['lang'] = "fr"
        feedly_detail['topics'] = self.category
        feedly_detail['items'] = [dict(item) for item in self.existing_items]

        # save self.existing_items to chinese_feedly_items.json
        with open('./dist/french_feedly_items.json', 'w', encoding='utf-8') as f:
            json.dump(dict(feedly_detail), f, ensure_ascii=False, indent=4)
