# from moviepy.video.io.VideoFileClip import VideoFileClip

# clip = VideoFileClip("videos/NecrosPOV.mp4")

# clipStart = 30
# clipEnd = 60

# subClip = clip.subclipped(clipStart, clipEnd)
# subClip.write_videofile('outputvideos/output.mp4', codec="libx264")

# print("Clip saved as output.mp4")

from dotenv import load_dotenv
import os
import requests
#this is for automatically downloading video for procesing
import subprocess

load_dotenv()

client_id = os.getenv("TWITCH_CLIENT_ID")
client_secret = os.getenv("TWITCH_CLIENT_SECRET")

url = "https://id.twitch.tv/oauth2/token"
payload = { 
    'client_id': client_id,
    'client_secret': client_secret,
    'grant_type': 'client_credentials',
}

response = requests.post(url, data=payload)
access_token = response.json()['access_token']
print('Access Token:', access_token)

headers = {
    "Client-ID": client_id,
    "Authorization": f"Bearer {access_token}"
}

user_login = 'jasontheween'
urlt = f"https://api.twitch.tv/helix/users?login={user_login}"

user_resp=requests.get(urlt, headers=headers).json()
user_id = user_resp['data'][0]['id']

videos_url = f"https://api.twitch.tv/helix/videos?user_id={user_id}&type=archive"
videos_resp = requests.get(videos_url, headers=headers).json()
print(videos_resp)

vods = videos_resp.get('data', [])
if vods:
    latest_vod = vods[0]
    video_url = latest_vod['url']
    print("Latest VOD URL:", video_url)
#this downloads the latest vod
subprocess.run(["streamlink", video_url, "best", "-o", "jasonrecentvod.mp4"])