# Squadron Bot

A self-hosted Discord bot designed to help manage competitive **War Thunder communities and regiments**.

## About

Squadron Bot is a Discord management bot built for competitive War Thunder communities and regiments. It aims to simplify everyday management tasks by bringing player administration, rank and role management, and weekly schedule organization into one place.

The project is designed to be self-hosted, allowing each community to run its own bot instance and manage its data independently.

Currently, the bot is available only **in Russian** and is under active development.

## Features

- **Player Management** : player registration, management and filtering.
- **Rank Management** : management of player ranks.
- **Role Management** : administration of Discord roles and Battle Rating roles.
- **Schedule Management** : retrieving and managing weekly War Thunder schedules.
- **Player Status Management** : tools for managing player statuses and administrative processes.

## Tech Stack

- Python
- discord.py
- PostgreSQL
- asyncpg
- Docker & Docker Compose
- BeautifulSoup4 & Requests

## Getting Started

### Requirements

Before running the bot, make sure you have:

- [Docker](https://www.docker.com/) and Docker Compose installed.
- A Discord account.
- A Discord application and bot created in the [Discord Developer Portal](https://discord.com/developers/applications).

### Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/YOUR_USERNAME/Squadron-Bot.git
   cd Squadron-Bot
   ```

2. **Create your Discord bot:**

   Open the Discord Developer Portal, create an application and add a bot to it.

   Make sure to enable the following Privileged Gateway Intents:
   - Server Members Intent
   - Message Content Intent

3. **Configure environment variables:**

   Create a `.env` file based on `.env.example` and fill in your own Discord credentials and database settings.

   You will need your bot token, application information and a database password. Make sure to keep your `.env` file private and never upload it to GitHub.

4. **Start the application:**

   ```bash
   docker compose up -d --build
   ```

   Docker Compose will build the bot, start the PostgreSQL database and launch the application. The database schema is initialized automatically on the first run.

5. **Check the logs:**

   ```bash
   docker compose logs -f bot
   ```

   Once the bot connects successfully, it is ready to use.

## Roadmap

Squadron Bot is currently in **Beta 0.1.0** and is still under active development. Some features are incomplete, and existing functionality may change as the project evolves.

Planned improvements include:

- **Logging and Error Handling** : improve error tracking and make problems easier to identify and debug.

- **Localization** : add support for multiple languages instead of Russian only.

- **Player Status Management** : expand workflows for managing players in reserve, pending removal and dismissed status.

- **Battle Statistics** : introduce individual player statistics and performance tracking.

- **Community Statistics** : provide an overview of regiment activity and member performance.

- **Code Improvements** : improve the project structure, maintainability and reliability as new features are added.

## Project Vision

The main goal of Squadron Bot is to provide a convenient management tool for competitive War Thunder communities and esports-oriented regiments.

The project is currently focused on War Thunder and its specific management needs. However, the long-term idea is to make the bot more flexible and adaptable, potentially allowing it to support other games and gaming communities in the future.

This is a gradual direction for the project, not a feature currently available.

## License

License information will be added in a future release.