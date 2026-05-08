import requests
import pandas as pd
import json
import time

API_KEY = "7c1e161d2056ef477ece0c430cdf3175"
BASE_URL = "https://webapi.bps.go.id/v1/api"
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

def fetch_json(url, params=None):
    try:
        response = requests.get(url, params=params, headers=HEADERS)
        if response.status_code == 200:
            return response.json()
        else:
            return None
    except Exception:
        return None

def get_metadata(domain, var_id):
    metadata = {}
    
    # 1. Turvar
    url = f"{BASE_URL}/list/model/turvar/domain/{domain}/var/{var_id}/key/{API_KEY}"
    res = fetch_json(url)
    if res and res['status'] == 'OK':
        metadata['turvar'] = {str(item['turvar_id']): item['turvar'] for item in res['data'][1]}
    
    # 2. Years
    url = f"{BASE_URL}/list/model/th/domain/{domain}/var/{var_id}/key/{API_KEY}"
    res = fetch_json(url)
    if res and res['status'] == 'OK':
        metadata['year'] = {str(item['th_id']): item['th'] for item in res['data'][1]}
        
    # 3. Vervar (Regions)
    url = f"{BASE_URL}/list/model/vervar/domain/{domain}/var/{var_id}/key/{API_KEY}"
    res = fetch_json(url)
    if res and res['status'] == 'OK':
        vervar_map = {str(item['kode_ver_id']): item['vervar'] for item in res['data'][1]}
def get_provinces():
    url = f"{BASE_URL}/domain/type/prov/key/{API_KEY}"
    res = fetch_json(url)
    prov_map = {}
    if res and res.get('status') == 'OK':
        for item in res['data'][1]:
            prov_map[item['domain_id'][:2]] = item['domain_name']
    return prov_map

def scrape_kabupaten_data(var_id, var_name, years):
    all_records = []
    
    for y_id in years:
        url = f"{BASE_URL}/list/model/data/domain/0000/var/{var_id}/key/{API_KEY}/th/{y_id}"
        res = fetch_json(url)
        
        if not res or res.get('status') != 'OK':
            continue

        data_dict = res.get('datacontent', res.get('data', {}))
        if not data_dict:
            continue

        years_meta = {str(item.get('th_id', item.get('val'))): item.get('th', item.get('label')) for item in res.get('year', [])}
        turvars_meta = {str(item.get('turvar_id', item.get('val'))): item.get('turvar', item.get('label')) for item in res.get('turvar', [])}
        vervars_meta = {str(item.get('kode_ver_id', item.get('val'))): item.get('vervar', item.get('label')) for item in res.get('vervar', [])}
        
        year_map_hardcoded = {
            "121": "2021",
            "122": "2022",
            "123": "2023",
            "124": "2024",
            "125": "2025",
            "126": "2026"
        }
        
        year_val = year_map_hardcoded.get(y_id, f"Year_{y_id}")

        for vervar_id, kab_name in vervars_meta.items():
            for turvar_id, turvar_val in turvars_meta.items():
                if "PDRB" in turvar_val or turvar_id == "1550": # Only want total PDRB, not specific expenditure components
                    key = f"{vervar_id}{var_id}{turvar_id}{y_id}0"
                    if key in data_dict:
                        all_records.append({
                            'domain_id': vervar_id,
                            'Kabupaten': kab_name,
                            'Tahun': year_val,
                            'Indikator': var_name,
                            'Nilai': data_dict[key]
                        })
    return all_records

if __name__ == "__main__":
    variables = [
        ("2193", "PDRB ADHB"),
        ("2194", "PDRB ADHK")
    ]
    years_to_fetch = ["126", "125", "124", "123", "122", "121"] # 2026 to 2021
    
    print("Fetching province mapping...")
    prov_map = get_provinces()
    
    all_records = []
    for var_id, var_name in variables:
        print(f"Scraping {var_name} for all Kabupatens...")
        records = scrape_kabupaten_data(var_id, var_name, years_to_fetch)
        all_records.extend(records)
        
    if all_records:
        df = pd.DataFrame(all_records)
        
        def get_prov(domain_id):
            return prov_map.get(str(domain_id)[:2], "Unknown Province")
            
        df['Provinsi'] = df['domain_id'].apply(get_prov)
        
        final_df = df.pivot_table(
            index=['Provinsi', 'Kabupaten', 'Tahun'], 
            columns='Indikator', 
            values='Nilai'
        ).reset_index()
        
        # Add empty perkapita columns as they are requested but not available in a single unified variable
        final_df['PDRB Perkapita ADHB'] = ""
        final_df['PDRB Perkapita ADHK'] = ""
        
        # Reorder columns
        cols = ['Provinsi', 'Kabupaten', 'Tahun', 'PDRB ADHB', 'PDRB ADHK', 'PDRB Perkapita ADHB', 'PDRB Perkapita ADHK']
        final_df = final_df[cols]
        
        output_file = "data_pdrb_kabupaten.csv"
        final_df.to_csv(output_file, index=False)
        print(f"\nSuccess! Data saved to {output_file}")
        print(f"Total rows: {len(final_df)}")
        print("No data collected.")
