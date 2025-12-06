import requests
def get_coin_price(coin):
    coin=coin.lower().replace(" ","-")
    url=f"https://api.coinmarketcap.com/data-api/v3/cryptocurrency/market-pairs/latest?slug={coin}&start=1&limit=1"
    headers={
        "User-Agent":"Mozilla/5.0",
        "Accept":"application/json"
    }
    response=requests.get(url,headers=headers)
    if response.status_code !=200:
        return "Alinmadi"
    data=response.json()
    print(data)
    try:
        price=data["data"]["marketPairs"][0]["price"]
        return price
    except:
        return "Tapilmadi"
coin=input("Daxil edin: ")
result=get_coin_price(coin)
print("Result:",result)