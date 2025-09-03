from telethon import TelegramClient
import asyncio
import json

data = []

class mainscraper:
    def __init__(self, api, hashapi):
        #self.client = TelegramClient('me', "27887293", "0c547cf24b77d0777203a623e56da3fc")
        self.api = api
        self.hashapi = hashapi 
        
    async def scrapingdata(self):
        api = self.api
        hashapi = self.hashapi
        client = TelegramClient('me', api, hashapi) 
        async with client:
            channellink = "https://t.me/airdropfind"    
            channel = await client.get_entity(channellink)
                
            async for i in client.iter_messages(channel, limit=100):
                    if i.text:
                        if "New Waitlist" in i.text or "New Airdrops" in i.text:
                                print(i.text)
                                data.append(i.text)
            return data
        




     
     




    
 



