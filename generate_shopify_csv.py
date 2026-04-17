import yaml
import csv

# Load your YAML config
with open('order_config.yaml', 'r') as f:
    data = yaml.safe_load(f)

# Create CSV file for Shopify import
with open('shopify_products.csv', 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['Handle', 'Title', 'Body HTML', 'Variant Price', 'Product Type', 'Tags'])
    
    for pack in data['script_packs']:
        # Build HTML list of features
        features_html = '<ul>' + ''.join(f'<li>{f}</li>' for f in pack['features']) + '</ul>'
        
        writer.writerow([
            pack['id'],                           # Handle (unique ID)
            pack['name'],                         # Title
            f'<h3>Features:</h3>{features_html}', # Body HTML
            pack['price'],                        # Price
            'Cronus Zen Script',                  # Product Type
            'pre-programmed, cronus zen'          # Tags
        ])

print(f"✅ CSV created: shopify_products.csv with {len(data['script_packs'])} products")
