# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class FeedlyItem(scrapy.Item):
    # define the fields for your item here like:
    title = scrapy.Field()
    description = scrapy.Field()
    icon = scrapy.Field()
    feedUrl = scrapy.Field()
    website = scrapy.Field()
    score = scrapy.Field()
    topics = scrapy.Field()
    bypass = scrapy.Field()
    pass


class FeedInfo(scrapy.Item):
    relevanceScore = scrapy.Field()
    leoScore = scrapy.Field()
    id = scrapy.Field()
    language = scrapy.Field()
    description = scrapy.Field()
    title = scrapy.Field()
    iconUrl = scrapy.Field()
    feedId = scrapy.Field()
    website = scrapy.Field()
    topics = scrapy.Field()
    subscribers = scrapy.Field()
    updated = scrapy.Field()
    velocity = scrapy.Field()
    created = scrapy.Field()
    visualUrl = scrapy.Field()
    partial = scrapy.Field()


class FeedlyDetail(scrapy.Item):
    language = scrapy.Field()
    lang = scrapy.Field()
    topics = scrapy.Field()
    items = scrapy.Field()
