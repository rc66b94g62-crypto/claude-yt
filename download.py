#!/usr/bin/env python3
"""指定した URL の動画を yt-dlp でダウンロードする。

使い方:
    python download.py <URL> [-o 出力先ディレクトリ] [--audio-only]
"""
import argparse
import sys

from yt_dlp import YoutubeDL


def main() -> int:
    parser = argparse.ArgumentParser(description="URL から動画をダウンロードします")
    parser.add_argument("url", help="動画の URL")
    parser.add_argument("-o", "--output-dir", default="downloads", help="保存先 (既定: downloads)")
    parser.add_argument("--audio-only", action="store_true", help="音声のみ (mp3) を保存")
    args = parser.parse_args()

    opts = {
        "outtmpl": f"{args.output_dir}/%(title).150B [%(id)s].%(ext)s",
        "noplaylist": True,
    }
    if args.audio_only:
        opts.update(
            format="bestaudio/best",
            postprocessors=[{"key": "FFmpegExtractAudio", "preferredcodec": "mp3"}],
        )
    else:
        opts.update(format="bv*+ba/b", merge_output_format="mp4")

    with YoutubeDL(opts) as ydl:
        return ydl.download([args.url])


if __name__ == "__main__":
    sys.exit(main())
