# Discord Music Bot

This project is a Discord bot that allows users to play music from YouTube within a Discord server. It provides various music commands and administrative functionalities to enhance the user experience.

## Features

- Play, pause, skip, and stop music commands.
- Search for YouTube videos and play them directly in voice channels.
- Administrative commands for managing the bot and server.

## Requirements

- Python 3.8 or higher
- Discord.py
- youtube-dl

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/discord-music-bot.git
   cd discord-music-bot
   ```

2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

3. Set up your environment variables:
   - Copy `.env.example` to `.env` and fill in your bot token and other necessary configurations.

## Usage

1. Run the bot:
   ```
   python src/bot.py
   ```

2. Invite the bot to your server using the OAuth2 URL generated in the Discord Developer Portal.

3. Use the music commands in your Discord server:
   - `!play <YouTube URL or search term>`
   - `!pause`
   - `!skip`
   - `!stop`

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.