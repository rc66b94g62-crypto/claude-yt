# claude-yt

URL を指定して yt-dlp で動画をダウンロードする小さなツールです。

## セットアップ

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

動画と音声の結合に `ffmpeg` が必要です。

## 使い方

```bash
.venv/bin/python download.py "<動画のURL>"            # downloads/ に mp4 で保存
.venv/bin/python download.py "<URL>" --audio-only      # 音声のみ mp3
.venv/bin/python download.py "<URL>" -o ./out          # 保存先を指定
```

自分の動画やダウンロードが許可されたコンテンツに限って使ってください。
