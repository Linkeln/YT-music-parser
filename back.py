import yt_dlp
from yt_dlp.utils import download_range_func
import os

URLS = 'https://www.youtube.com/watch?v=JnaRmg8jd5k'


def get_info(URLS):
    ydl_opts_info = {
        'format': 'm4a/bestaudio/best',
        # ℹ️ See help(yt_dlp.postprocessor) for a list of available Postprocessors and their arguments
        'postprocessors': [{  # Extract audio using ffmpeg
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp4',
        }]
    }

    with yt_dlp.YoutubeDL(ydl_opts_info) as ydl:
        info = ydl.extract_info(URLS, download=False)
    return info


# ydl.download(URLS, )
# print(info['chapters'])

def cut_download_via_chapters(info, URLS):
    for chapter in info['chapters']:
        if not os.path.isfile(chapter['title'] + ".%(ext)s"):
            ydl_opts_download = {
            'format': 'm4a/bestaudio/best',
            # ℹ️ See help(yt_dlp.postprocessor) for a list of available Postprocessors and their arguments
            'download_ranges' : download_range_func(None, [(chapter['start_time'], chapter['end_time'])]),
            'force_keyframes_at_cuts' : True,
            'outtmpl' : chapter['title'] + ".%(ext)s"
            
            }
            with yt_dlp.YoutubeDL(ydl_opts_download) as ydl:
                info = ydl.extract_info(URLS)
    return True


# с новым годом
# с новым счастьем
# скорее всего придется использовать параметр downlod_ranges
# написать цикл который будет вытягивать отрезки в словарь и в цикле скачивать муть