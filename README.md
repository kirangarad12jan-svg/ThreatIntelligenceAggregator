# Threat Intelligence Aggregator

A Python-based Threat Intelligence Aggregator that collects, parses, normalizes, and correlates Indicators of Compromise (IOCs) from multiple feeds.

## Features

- IOC feed ingestion
- Indicator parsing (IP, domain, URL, hash)
- Data normalization
- Correlation engine
- Blocklist generation
- Threat intelligence reporting

## Technologies Used

- Python
- Requests
- Regex
- JSON / CSV

## Installation

Clone the repository:

git clone https://github.com/yourusername/threat-intelligence-aggregator.git

Install dependencies:

pip install -r requirements.txt

Run the project:

python main.py

## Output

The system generates:

- blocklist.json
- blocklist.csv
- Threat Intelligence report

## Project Structure

core/ → parsing and correlation modules  
feeds/ → feed ingestion  
exporters/ → blocklist and report generation  

## Author

Cybersecurity Threat Intelligence Project