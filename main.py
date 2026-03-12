from youtube_transcript_api import YouTubeTranscriptApi
ytt_api = YouTubeTranscriptApi()
fetched_script = ytt_api.fetch('E3oG313_kps')
print(fetched_script)
