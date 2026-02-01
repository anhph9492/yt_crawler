from fastapi import APIRouter
from service.yt_service import channel, playlist_items, video_details

API_KEY = "AIzaSyB_J2nlwDU1mGzzsAKQHonKWW9D5dpTujY"

router = APIRouter()

@router.get("/channels/{forHandle}")
async def root(forHandle: str):
    result = await channel(forHandle)
    return result

@router.get("/playlist-items/{channel_id}")
async def get_playlists(channel_id: str):
    return await playlist_items(channel_id)

@router.get("/videos/{video_id}")
async def videos(video_id: str):
    return await video_details(video_id)

@router.get("/test")
async def test():
    return {"message": "YouTube Route is working!"} 