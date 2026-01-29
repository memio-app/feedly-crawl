# Feedly Scraper

This project is a web scraping tool built using the Scrapy framework. It is designed to scrape content from Feedly for multiple languages.

## Features

- Scrapes Feedly content for the following languages:
  - English
  - Chinese
  - French
  - German
  - Italian
  - Japanese
  - Korean
  - Polish
  - Portuguese
  - Russian
  - Spanish
- Uses Scrapy for efficient and scalable web scraping.

## Prerequisites

- Python 3.7 or higher
- Scrapy library installed (`pip install scrapy`)
- requests library installed (`pip install requests`)

## Installation

Clone the repository:

 ```bash
 git clone <repository-url>
 cd <repository-folder>
 ```

## Usage

Run the `start.py` script to execute all the scrapers for the supported languages:
```bash
python feedly/start.py
```

Each language-specific scraper will run sequentially.

## Project Structure

- `feedly/start.py`: Main script to execute all scrapers.
- `.gitignore`: Specifies files and directories to be ignored by Git.
- `requirements.txt`: Contains the list of dependencies for the project.

## Notes

- Scraped data will be stored in the default Scrapy output format (e.g., JSON, CSV, or database) as configured in the Scrapy settings.
- Ensure that the target websites comply with web scraping policies and terms of service.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.