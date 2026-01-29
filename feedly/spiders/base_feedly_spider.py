import scrapy

import requests
from feedly.items import FeedlyItem
import json


def parse_feedly_item(elm, keyword):
    item = FeedlyItem()
    item['title'] = elm.get("title")
    item['description'] = elm.get("description")
    item['icon'] = elm.get("visualUrl", elm.get("iconUrl"))

    feed_id = elm.get("feedId")
    # remove "feed/" prefix if it exists
    if feed_id.startswith("feed/"):
        feed_id = feed_id[5:]
    item['feedUrl'] = feed_id

    item['website'] = elm.get("website", "")
    item['score'] = elm.get("leoScore")
    item['topics'] = elm.get("topics", [])

    # check item['topics'] contains keyword, if not add keyword to item['topics']
    if keyword not in item['topics']:
        item['topics'].append(keyword)

    print(f"Processing item: {item['title']} with feedUrl: {item['feedUrl']}")

    if item['score'] > 0:
        return item

    return None


class BaseFeedlySpider(scrapy.Spider):
    existing_items = []

    def parse_response(self, response):
        # get request url
        request_url = response.request.url
        # get keyword from request url
        keyword = request_url.split("/")[-1].split("?")[0]
        print(f"Processing keyword: {keyword}")

        feedly_elms = json.loads(response.text).get("feedInfos", [])
        # new items list
        feedly_items = []
        for elm in feedly_elms:
            item = parse_feedly_item(elm, keyword)
            if item is not None:
                feedly_items.append(item)

        existing_items_dict = {item['feedUrl']: item for item in self.existing_items}

        # if existing_items does contain new items via feedUrl, add this item to existing_items
        for item in feedly_items:
            if item['feedUrl'] not in existing_items_dict:
                if item['score'] >= 100:
                    success = self.test_feedUrl(item['feedUrl'])
                    # add bypass field to item
                    item['bypass'] = success
                else:
                    item['bypass'] = False

                if item['bypass']:
                    self.existing_items.append(item)

        self.existing_items.sort(key=lambda x: x.get('score', 0), reverse=True)

    def test_feedUrl(self, url):
        # test url if is valid feedUrl
        # proxy = {
        #     'http': 'http://www.123proxy.cn:36920',
        # }
        try:
            x = requests.get(url)
            # 返回 http 的状态码
            print(x.status_code)
            # log response status
            if 200 <= x.status_code < 400:
                return True
            return False
        except Exception as e:
            print(f"Error testing feedUrl {url}: {e}")
            return False
