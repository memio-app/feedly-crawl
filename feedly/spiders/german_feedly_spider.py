import scrapy

from feedly.items import FeedlyDetail

from feedly.spiders.base_feedly_spider import BaseFeedlySpider
import json


# scrapy crawl english_feedly
class GermanFeedlySpider(BaseFeedlySpider):
    name = "german_feedly"
    allowed_domains = ['api.feedly.com']
    category = ["news", "kultur", "marketing", "wirtschaft",
                "sport", "automobil", "architektur", "design",
                "photography", "food", "diy", "fashion",
                "kino"]

    async def start(self):


        base_url = "https://api.feedly.com/v3/recommendations/topics/{{keyword}}?locale=de"

        for keyword in self.category:
            real_url = base_url.replace("{{keyword}}", keyword)
            yield scrapy.Request(url=real_url, callback=self.parse)

    def parse(self, response):
        self.parse_response(response)

        feedly_detail = FeedlyDetail()
        feedly_detail['language'] = "german"
        feedly_detail['lang'] = "de"
        feedly_detail['topics'] = self.category
        feedly_detail['items'] = [dict(item) for item in self.existing_items]

        # save self.existing_items to chinese_feedly_items.json
        with open('./dist/german_feedly_items.json', 'w', encoding='utf-8') as f:
            json.dump(dict(feedly_detail), f, ensure_ascii=False, indent=4)
