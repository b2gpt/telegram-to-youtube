from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import pickle, os, json

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

def youtube_authenticate():
    creds = None
    if os.path.exists("token.pickle"):
        with open("token.pickle", "rb") as token:
            creds = pickle.load(token)
    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file("client_secret.json", SCOPES)
        creds = flow.run_console()
        with open("token.pickle", "wb") as token:
            pickle.dump(creds, token)
    return build("youtube", "v3", credentials=creds)

youtube = youtube_authenticate()

def upload_video(file_path, title="Telegram Video", description="Uploaded via bot"):
    from googleapiclient.http import MediaFileUpload
    request = youtube.videos().insert(
        part="snippet,status",
        body={
            "snippet": {"title": title, "description": description},
            "status": {"privacyStatus": "public"},
        },
        media_body=MediaFileUpload(file_path)
    )
    response = request.execute()
    print("Uploaded:", response['id'])
    return response['id']

def update_json(video_id, title):
    json_file = "videos.json"
    data = []

    if os.path.exists(json_file):
        with open(json_file, "r") as f:
            data = json.load(f)

    data.append({"title": title, "id": video_id})

    with open(json_file, "w") as f:
        json.dump(data, f, indent=2)
