import yt_dlp



URLS = 'https://www.youtube.com/watch?v=JnaRmg8jd5k'

ydl_opts = {
    'format': 'm4a/bestaudio/best',
    # ℹ️ See help(yt_dlp.postprocessor) for a list of available Postprocessors and their arguments
    'postprocessors': [{  # Extract audio using ffmpeg
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp4',
    }]
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(URLS, download=False)


print(info['chapters'])


# скорее всего придется использовать параметр downlod_ranges