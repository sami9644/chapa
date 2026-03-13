import requests
import time

def initialize_payment(secret_key, amount, email, tx_ref, callback_url, return_url):
    """Step 1: Get the checkout URL for the user"""
    url = "https://api.chapa.co/v1/transaction/initialize"
    headers = {'Authorization': f'Bearer {secret_key}'}
    
    payload = {
        'amount': str(amount),
        'currency': 'ETB',
        'email': email,
        'tx_ref': tx_ref,
        'callback_url': callback_url,
        'return_url': return_url,
    }

    response = requests.post(url, json=payload, headers=headers)
    response.raise_for_status() # Good practice to catch HTTP errors
    return response.json()['data']['checkout_url']

def verify_payment(secret_key, tx_ref):
    """Step 2: Check if the payment was actually successful"""
    url = f"https://api.chapa.co/v1/transaction/verify/{tx_ref}"
    headers = {'Authorization': f'Bearer {secret_key}'}
    
    response = requests.get(url, headers=headers)
    data = response.json()
    
    if data.get('status') == 'success' and data.get('data', {}).get('status') == 'success':
        return True
    return False

# This only runs if you run this file directly, not when imported
if __name__ == "__main__":
    print("Running test flow...")

