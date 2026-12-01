from dataclasses import dataclass

WORD_LIST_FIELDS = (
    "title_exclude",
    "description_exclude",
    "title_must_include",
    "description_must_include",
    "title_first_word_exclude",
)


def _normalize_words(words):
    if isinstance(words, str):
        words = [words]
    return [word.lower() for word in words if word.strip()]


@dataclass
class ItemMonitor:
    search_query: str
    latitude: str
    longitude: str
    max_distance: str
    condition: str
    min_price: str
    max_price: str
    title_exclude: list[str]
    description_exclude: list[str]
    title_must_include: list[str]
    description_must_include: list[str]
    title_first_word_exclude: list[str]

    def __post_init__(self):
        for name in WORD_LIST_FIELDS:
            setattr(self, name, _normalize_words(getattr(self, name)))

    @classmethod
    def load_from_json(cls, json_data):
        return cls(**json_data)
