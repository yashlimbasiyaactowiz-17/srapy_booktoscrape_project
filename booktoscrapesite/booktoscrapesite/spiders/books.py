from urllib.parse import urljoin
import scrapy

class BooksSpider(scrapy.Spider):
    name = "books"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com/"]

    def parse(self, response):

        cards = response.xpath("//ol//article")

        for card in cards:
            # title
            b_title = card.xpath(".//h3//a/@title").get()

            # ratings
            ratings = card.xpath(".//p[contains(@class,'star-rating')]/@class").get()
            rating = ratings.split()[-1]

            # images
            images = card.xpath(".//img/@src").get()
            img_url = response.urljoin(images)

            # prices
            price = card.xpath(".//p[@class='price_color']/text()").get()

            # availability
            availablity = card.xpath("normalize-space(.//p[contains(@class,'instock')])").get()

            book_details = {
                "book_title": b_title,
                "book_image": img_url,
                "book_price": price,
                "book_rating": rating,
                "book_instock": availablity,
            }

            yield book_details

        # next page
        next_page = response.xpath("//li[@class='next']//a/@href").get()

        if next_page:
            yield response.follow(next_page, callback=self.parse)