import string
import httpx
import motor.motor_asyncio

MONGODB_URI="mongodb+srv://anhph9492:forever9492@cluster0.xvgzewq.mongodb.net/big_dash?retryWrites=true&w=majority&appName=Cluster0"
API_KEY="AIzaSyB_J2nlwDU1mGzzsAKQHonKWW9D5dpTujY"

client = motor.motor_asyncio.AsyncIOMotorClient(MONGODB_URI)
db = client.big_dash
collection = db.yt_api_cache

# fetch youtube api with etag caching
async def yt_api_fetch(url, etag=None):
    print("🌐 Fetching URL:", url)

    # get etag from cache database with url
    cached = await collection.find_one({"url": url})
    if cached:
        etag = cached.get("etag")
    
    headers = {}
    if etag:
        print("🔖 Using ETag:", etag)
        headers["If-None-Match"] = etag

    async with httpx.AsyncClient(timeout=10) as client:
        resp = await client.get(url, headers=headers)

        if resp.status_code == 304:
            print("🔄 Not Modified - Using Cache")
            # get data from cache database with etag and url
            cached = await collection.find_one({"url": url, "etag": etag})
            if cached:
                print("📦 Fetched from cache")
                return cached["data"]
            else:
                resp.raise_for_status()
                data = resp.json()
                # store to cache
                await collection.update_one({"url": url}, {"$set": {"etag": data["etag"], "data": data}}, upsert=True)
                print("🚀 Fetched from API - 01 ", data)
                return data

        resp.raise_for_status()
        data = resp.json()
        # store to cache
        await collection.update_one({"url": url}, {"$set": {"etag": data["etag"], "data": data}}, upsert=True)
        print("🚀 Fetched from API - 02 ", data)
        return data

# get channel by forHandle
async def channel(forHandle = str):
    url = f"https://youtube.googleapis.com/youtube/v3/channels?part=snippet,contentDetails,statistics&forHandle={forHandle.lower()}&key={API_KEY}"
    resp = await yt_api_fetch(url)
    return resp

# get public video of a channel by playlist id - newest first
async def playlist_items(playlist_id = str):
    url = f"https://www.googleapis.com/youtube/v3/playlistItems?part=contentDetails%2Csnippet&playlistId={playlist_id}&key={API_KEY}&maxResults=20"
    resp = await yt_api_fetch(url)
    return resp

# get video details by video id
async def video_details(video_id = str):
    url = f"https://www.googleapis.com/youtube/v3/videos?part=statistics%2Csnippet&id={video_id}&key={API_KEY}"
    resp = await yt_api_fetch(url)
    return resp
    