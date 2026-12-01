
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

  Create an `args.json` file with your search parameters. This file tells Wallamonitor what items you’re looking for, such as price range, condition, and other criteria. You can set multiple search configurations within this file.
  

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
  | `title_first_word_exclude` | List of words. Items whose title starts with one of these words will be excluded.                         | `["juego"]`              | No               |

Check out [args.json](./args.json) for an example

  ## Usage 🚀

  1. Ensure your `args.json` file is filled out with the parameters you’d like Wallamonitor to use for its searches.
  2. Run Wallamonitor:

     ```bash
     python3 wallamonitor.py
     ```

  The bot will monitor Wallapop periodically (default 15s) and send notifications to your specified Telegram channel whenever new items match your criteria.

  ## Docker Setup 🐳

  Docker uses the same configuration as a local install: the `.env` file and `args.json`. A single container runs every search in `args.json`.

  ### Prerequisites

  - [Docker](https://docs.docker.com/get-docker/) with the Compose plugin (`docker compose`)

  ### Steps

  1. Create the `.env` file and fill in your Telegram credentials:
     ```bash
     cp .env.example .env
     ```

  2. Edit `args.json` with your searches (see [Configuration](#configuration-)). You can put several searches in the same file.

  3. Build and start the container:
     ```bash
     docker compose up -d
     ```

  ### Common commands

  | Task | Command |
  |------|---------|
  | Follow the logs | `docker compose logs -f` |
  | Apply changes to `args.json` | `docker compose restart` |
  | Apply code changes (after `git pull`) | `docker compose up -d --build` |
  | Stop and remove the container | `docker compose down` |

  `args.json` is mounted read-only and is not copied into the image, so changing your searches does not require a rebuild. If `args.json` is missing, `docker compose up` fails with `bind source path does not exist`.

  Log timestamps use the `Europe/Madrid` timezone. To change it, edit `TZ` in `docker-compose.yml`.


  ---

  Feel free to reach out if you have any issues with Wallamonitor or have suggestions to improve it. Happy shopping! 🛒📲
