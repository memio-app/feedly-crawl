import scrapy

from feedly.items import FeedlyDetail

from feedly.spiders.base_feedly_spider import BaseFeedlySpider
import json


# scrapy crawl english_feedly
class EnglishFeedlySpider(BaseFeedlySpider):
    name = "english_feedly"
    allowed_domains = ['api.feedly.com']
    category = ["advertising", "automotive", "pharma", "cybersecurity",
                "energy", "finance", "food", "healthcare",
                "manufacturing", "media", "medical-devices", "real-estate",
                "retail", "telecom", "travel",
                "entrepreneurship", "leadership", "economics",
                "programming", "seo", "management", "photography",
                "data-science", "writing", "creativity", "content-marketing", "marketing",
                "comics", "gaming", "music", "culture", "crafts", "dating",
                ]

    async def start(self):
        base_url = "https://api.feedly.com/v3/recommendations/topics/{{keyword}}?locale=en"

        for keyword in self.category:
            real_url = base_url.replace("{{keyword}}", keyword)
            yield scrapy.Request(url=real_url, callback=self.parse)

    def parse(self, response):
        # get keyword from response url
        self.parse_response(response)

        feedly_detail = FeedlyDetail()
        feedly_detail['language'] = "english"
        feedly_detail['lang'] = "en"
        feedly_detail['topics'] = self.category
        feedly_detail['items'] = [dict(item) for item in self.existing_items]

        # save self.existing_items to chinese_feedly_items.json
        with open('./dist/english_feedly_items.json', 'w', encoding='utf-8') as f:
            json.dump(dict(feedly_detail), f, ensure_ascii=False, indent=4)
