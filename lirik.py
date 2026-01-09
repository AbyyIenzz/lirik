# <!--
# abylolipop
#

import time
import sys

def animate_text(text, delay=0.05):
    
    # pakai sys.stdout.write biar tetap bisa ngeprint satu-satu di Trinket
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()  # paksa keluarin karakter sekarang juga
        time.sleep(delay)
    sys.stdout.write('\n')  # newline setelah selesai

def sing_lyric(lyric, delay, speed, line_delay=0):
    time.sleep(delay)
    animate_text(lyric, speed)
    time.sleep(line_delay)

def sing_song():
    lyrics = [
        ["Tante...", 0.08],
        ["Sudah terbiasa terjadi tante...", 0.09],
        ["Teman datang cuma kalo butuh saja...", 0.08],
        ["Coba kalau lagi susah...", 0.15],
        ["Mereka semua menghilaaaaang...", 0.15],
    ]
    
    delays = [0.3, 0.5, 0.5, 0.5, 0.5]

    for i in range(len(lyrics)):
        lyric, speed = lyrics[i]
        sing_lyric(lyric, delays[i], speed, 0)

def show_title(title, deco='=', delay=0.03):
    # tampilkan garis dekorasi, judul, lalu garis lagi
    border = deco * len(title)
    animate_text(border, delay)
    animate_text(title, delay)
    animate_text(border, delay)
    time.sleep(0.2)


if __name__ == '__main__':
    show_title('Judul: Tante', deco='=', delay=0.02)
    sing_song()
