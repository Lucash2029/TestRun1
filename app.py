import os
import requests

def find_seattle_leads(business_type):
    """
    Queries local business registry data via Serper API,
    filters for missing websites, and prints a target lead sheet.
    """
    # 1. Grab your secure map lookup key from the environment variables
    api_key = os.environ.get("SERPER_API_KEY") or os.environ.get("GOOGLE_PLACES_API_KEY")
    
    if not api_key:
        print("⚠️ Error: Missing Map API Key in environment variables!")
        return

    url = "https://serper.dev"
    payload = {
        "q": f"{business_type} in Seattle",
        "gl": "us",
        "hl": "en"
    }
    headers = {
        'X-API-KEY': api_key,
        'Content-Type': 'application/json'
    }

    print(f"Searching for {business_type} listings in Seattle...")
    try:
        response = requests.post(url, json=payload, headers=headers)
        if response.status_code != 200:
            print(f"API Error: Status code {response.status_code}")
            return
            
        places = response.json().get('places', [])
        leads = []

        # 2. Check each business record for a missing website
        for place in places:
            name = place.get('title', 'Unknown Name')
            website = place.get('website')
            phone = place.get('phoneNumber', 'No Phone Listed')
            address = place.get('address', 'No Address Listed')
            category = place.get('category', 'N/A')

            # Filter: Keep it only if the website field is completely empty
            if not website:
                leads.append({
                    "Name": name,
                    "Phone": phone,
                    "Address": address,
                    "Category": category
                })

        # 3. Print out your clean business targets
        print(f"\n Found {len(leads)} businesses without a website:")
        print("-" * 60)
        for i, lead in enumerate(leads, 1):
            print(f"{i}. {lead['Name']}")
            print(f"   Category: {lead['Category']}")
            print(f"   Phone:    {lead['Phone']}")
            print(f"   Address:  {lead['Address']}")
            print("-" * 60)

    except Exception as e:
        print(f"An error occurred: {e}")

# Run the finder for common service business niches
if __name__ == "__main__":
    # You can change 'food trucks' to 'bakeries', 'roofing contractors', 'mechanics', etc.
    find_seattle_leads("food trucks")
