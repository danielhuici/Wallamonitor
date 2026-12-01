from dataclasses import dataclass


@dataclass(frozen=True, eq=False)
class WallapopArticle:
    id: str
    title: str
    description: str
    price: float
    currency: str
    location: str
    allows_shipping: bool
    url: str

    @classmethod
    def load_from_json(cls, json_data):
        return cls(
            json_data['id'],
            json_data['title'],
            json_data['description'],
            json_data['price']['amount'],
            json_data['price']['currency'],
            json_data['location']['city'],
            json_data['shipping']['user_allows_shipping'],
            json_data['web_slug']
        )

    def __eq__(self, article):
        return self.id == article.id

    def __str__(self):
        return f"Article(id={self.id}, title='{self.title}', " \
               f"price={self.price} {self.currency}, url='{self.url}')"
