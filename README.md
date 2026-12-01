
  # Wallamonitor 📲 
  **Automate your Wallapop searches and get notified on Telegram when new items are listed!**  
  This bot periodically searches Wallapop for new items based on your specific parameters and sends real-time notifications to your designated Telegram channel.

  ## Table of Contents
  - [Setup](#setup-)
  - [Configuration](#configuration-)
  - [Usage](#usage-)
  - [Docker Setup](#docker-setup-)

  ## Setup 🔧

  1. Install required packages:
     ```bash
     pip3 install -r requirements.txt
     ```

  2. Configure your Telegram credentials in a `.env` file (used by both local and Docker runs):
     ```env
     TELEGRAM_BOT_TOKEN=Your_Telegram_Bot_Token
     TELEGRAM_CHANNEL_ID=@Your_Telegram_Channel_ID
     ```

  ## Configuration 🛠️

  Create or edit `searches/args.json` with your runtime search parameters. This file tells Wallamonitor what items you’re looking for, such as price range, condition, and other criteria. You can set multiple search configurations within this file. Files under `searches/examples/` are examples and are not loaded at runtime.
  

  ### Parameters:
  | Parameter                  | Description                                                                                               | Example                  | Mandatory         |
  |----------------------------|-----------------------------------------------------------------------------------------------------------|--------------------------|-------------------|
  | `search_query`             | Main search term. Only items containing this phrase in their title will be found.                         | `"laptop"`               | **Yes**          |
  | `min_price`                | Minimum item price.                                                                                       | `"100"`                  | **Yes**          |
  | `max_price`                | Maximum item price.                                                                                       | `"500"`                  | **Yes**          |
  | `latitude`                 | Latitude of your location for distance-based filtering.                                                   | `"40.4165"`              | No               |
  | `longitude`                | Longitude of your location for distance-based filtering.                                                  | `"-3.70256"`             | No               |
  | `max_distance`             | Search range (in kilometers) from the specified latitude/longitude. Use `"0"` for no limit.               | `"10"`                   | No               |
  | `condition`                | Item condition to filter by. Options: `all`, `new`, `as_good_as_new`, `good`, `fair`, `has_given_it_all`. | `"good"`                 | No               |
  | `title_exclude`            | List of words that, if present in the title, will exclude an item.                                        | `["broken", "parts"]`    | No               |
  | `description_exclude`      | List of words that, if present in the description, will exclude an item.                                  | `["damaged"]`            | No               |
  | `title_must_include`       | List of required words in the title. If none of these words appear, the item will be excluded.            | `["Intel", "i5"]`        | No               |
  | `description_must_include` | List of required words in the description. If none of these words appear, the item will be excluded.      | `["working"]`            | No               |
   | `title_first_word_exclude` | List of first words that exclude an item when they match its title.                                     | `["juego"]`              | No               |

Use [searches/examples/example.json](./searches/examples/example.json) as a template for creating `searches/args.json`. Files under `searches/examples/` are examples only; Docker mounts `searches/args.json` as `/app/args.json`.

```json
[
  {
    "search_query": "ps4",
    "latitude": "40.4165",
    "longitude": "-3.70256",
    "max_distance": "0",
    "condition": "all",
    "min_price": "20",
    "max_price": "80",
    "title_exclude": ["DualShock", "Volante"],
    "description_exclude": [],
    "title_must_include": [],
    "title_first_word_exclude": ["juego"],
    "description_must_include": []
  },
  {
    "search_query": "3ds",
    "max_distance": "0",
    "latitude": "40.4165",
    "longitude": "-3.70256",
    "condition": "all",
    "min_price": "15",
    "max_price": "70",
    "title_first_word_exclude": ["juego"],
    "title_exclude": ["pokemon", "Pokemon"],
    "description_exclude": [],
    "title_must_include": [],
    "description_must_include": []
  }
]
```

  ## Usage 🚀

  1. Ensure your `searches/args.json` file is filled out with the parameters you’d like Wallamonitor to use for its searches.
  2. Run Wallamonitor:

     ```bash
     python3 wallamonitor.py
     ```

   The bot will monitor Wallapop periodically (default 60s) and send notifications to your specified Telegram channel whenever new items match your criteria.

  ### Environment Variables

  Create a `.env` file in the project root. `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHANNEL_ID` are required; the remaining variables are optional and time values are in seconds.

  | Variable | Required | Default | Description |
  |----------|----------|---------|-------------|
  | `TELEGRAM_BOT_TOKEN` | Yes | None | Bot token from Telegram BotFather. e.g. `123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11`. |
  | `TELEGRAM_CHANNEL_ID` | Yes | None | Telegram channel or chat ID where articles are sent. e.g. `-1001234567890`. |
  | `REQUEST_SLEEP_TIME` | No | `60` | Delay after each search cycle before checking Wallapop again. |
  | `REQUEST_RETRY_TIME` | No | `5` | Delay before retrying a failed Wallapop request. |
  | `ERROR_SLEEP_TIME` | No | `30` | Delay before restarting a worker after an unexpected error. |
  | `NOTIFIED_ARTICLES_LIMIT` | No | `300` | Maximum number of recent articles each search worker keeps in memory to avoid repeat notifications. |
  | `TZ` | No | `Europe/Madrid` | Container timezone used for logs and scheduled processes. |

  ```env
  TELEGRAM_BOT_TOKEN=Your_Telegram_Bot_Token
  TELEGRAM_CHANNEL_ID=@Your_Telegram_Channel_ID
  REQUEST_SLEEP_TIME=60
  REQUEST_RETRY_TIME=5
  ERROR_SLEEP_TIME=30
  NOTIFIED_ARTICLES_LIMIT=300
  TZ=Europe/Madrid
  ```

  ## Docker Setup 🐳

  Wallamonitor can be easily deployed using Docker, which provides an isolated environment and simplifies dependency management.

  ### Prerequisites

  - Docker installed on your system ([Download Docker](https://www.docker.com/get-started))
  - Docker Compose (usually included with Docker Desktop)

  ### Environment Setup

  1. Create a `.env` file in the project root with your Telegram credentials:
     ```env
     TELEGRAM_BOT_TOKEN=Your_Telegram_Bot_Token
     TELEGRAM_CHANNEL_ID=@Your_Telegram_Channel_ID
     ```

  2. Copy `searches/examples/example.json` to `searches/args.json` and edit it for the searches you want to monitor. Keep latitude and longitude empty to search without a location filter, or set both to enable distance-based filtering. Docker mounts this runtime file as `/app/args.json`.
     ```bash
     docker-compose up -d wallamonitor-example
     ```

  2. **Add your own monitoring service:**
     
     Edit `docker-compose.yml` and add a new service (uncomment and modify the laptops example):
     ```yaml
     wallamonitor-laptops:
       <<: *wallamonitor-base
       container_name: wallamonitor-laptops
       volumes:
         - ./searches/examples/laptops.json:/app/args.json:ro
     ```

  3. **Run multiple monitors simultaneously:**
     ```bash
     docker-compose up -d
     ```
     
     This will start all configured services at once, each monitoring different search criteria.

  4. **View logs:**
     ```bash
     docker-compose logs -f wallamonitor-example
     ```

  5. **Stop the services:**
     ```bash
     docker-compose down
     ```


  ---

  Feel free to reach out if you have any issues with Wallamonitor or have suggestions to improve it. Happy shopping! 🛒📲
