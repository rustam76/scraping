# BPS API Documentation Summary

The BPS (Badan Pusat Statistik) API provides programmatic access to statistical data in Indonesia, including PDRB (Produk Domestik Regional Bruto).

## Authentication
To use the API, you must obtain an **API Key (Token)** from the [BPS API Portal](https://webapi.bps.go.id/developer).
- **Method**: The key is passed as a URL parameter: `key/{your_api_key}`.

## Base URL
All API requests start with: `https://webapi.bps.go.id/v1/api`

## Key Endpoints

### 1. Domain List
`https://webapi.bps.go.id/v1/api/domain/key/{key}`
- Retrieves a list of domains (Central, Provinces, and Regencies).
- Use this to find the 4-digit code for the region (e.g., `0000` for Indonesia, `1100` for Aceh).

### 2. Subject List
`https://webapi.bps.go.id/v1/api/list/model/subject/domain/{domain}/key/{key}`
- Used to find the category of data. PDRB is typically under subjects related to "Neraca Regional" or "Produk Domestik Regional Bruto".

### 3. Variable List
`https://webapi.bps.go.id/v1/api/list/model/var/domain/{domain}/subject/{subject}/key/{key}`
- Used to find the specific **Variable IDs** for indicators like:
  - PDRB Atas Dasar Harga Berlaku (ADHB)
  - PDRB Atas Dasar Harga Konstan (ADHK)
  - PDRB Perkapita

### 4. Data Retrieval
`https://webapi.bps.go.id/v1/api/list/model/data/domain/{domain}/var/{var}/key/{key}`
- Fetches the actual values for a specific variable and domain.
- **Parameters**:
  - `year`: Selected year(s).
  - `turvar`: Vertical variable (often used for regional breakdowns within a domain).
  - `vervar`: Unit or variation of the data.

## Scraping Script
The `scrape_pdrb.py` script automates the data extraction process.

### Features
- Fetches metadata (Regions, Years, Turvar) for accurate mapping.
- Fetches PDRB and PDRB Perkapita data for multiple years (2021-2023).
- Handles both ADHB (Atas Dasar Harga Berlaku) and ADHK (Atas Dasar Harga Konstan).
- Pivots the data into a clean CSV format.

### How to Run
1. Ensure `requests` and `pandas` are installed:
   ```bash
   pip install requests pandas
   ```
2. Run the script:
   ```bash
   python scrape_pdrb.py
   ```
3. The output will be saved as `data_pdrb_indonesia.csv`.

## Data Description
The resulting CSV contains:
- **Wilayah**: Province name.
- **Tahun**: Year of the data.
- **PDRB ADHB**: PDRB Atas Dasar Harga Berlaku.
- **PDRB ADHK**: PDRB Atas Dasar Harga Konstan 2010.
- **PDRB Perkapita ADHB**: PDRB Per Kapita Atas Dasar Harga Berlaku.
- **PDRB Perkapita ADHK**: PDRB Per Kapita Atas Dasar Harga Konstan 2010.
