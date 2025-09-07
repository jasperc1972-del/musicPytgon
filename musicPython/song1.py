from midiutil import MIDIFile
import random

# 初始化 MIDI
midi = MIDIFile(1)
track = 0
tempo = 120
midi.addTempo(track, 0, tempo)

# 樂器通道設定
melody_ch = 0
chord_ch = 1
bass_ch = 2
drum_ch = 9  # 打擊樂固定通道

# 樂器音色
midi.addProgramChange(track, melody_ch, 0, 0)    # 鋼琴
midi.addProgramChange(track, chord_ch, 0, 24)    # 吉他
midi.addProgramChange(track, bass_ch, 0, 33)     # 電貝斯

# 音階與和弦池
scale = [60, 62, 64, 65, 67, 69, 71, 72]         # C 大調
melody_high = [72, 74, 76, 77, 79]               # 高音旋律
bass_notes = [36, 38, 40, 41]                    # 低音貝斯

# 段落設計（總長度約 90 秒）
sections = [
    {"name": "起", "bars": 8, "chords": [[60, 64, 67]], "melody": scale},
    {"name": "承", "bars": 12, "chords": [[60, 64, 67], [65, 69, 72]], "melody": melody_high},
    {"name": "轉", "bars": 20, "chords": [[69, 72, 76], [62, 65, 69]], "melody": scale},
    {"name": "合", "bars": 10, "chords": [[60, 64, 67]], "melody": scale},
    {"name": "結尾", "bars": 5, "chords": [[60, 64, 67]], "melody": scale}
]

# 打擊樂模式
def add_drums(start, intensity=1.0):
    midi.addNote(track, drum_ch, 36, start, 0.5, int(100 * intensity))      # Bass drum
    midi.addNote(track, drum_ch, 42, start + 1, 0.5, int(80 * intensity))   # Hi-hat
    midi.addNote(track, drum_ch, 38, start + 2, 0.5, int(90 * intensity))   # Snare
    midi.addNote(track, drum_ch, 42, start + 3, 0.5, int(80 * intensity))   # Hi-hat

# 建構音樂
current_bar = 0
for section in sections:
    bars = section["bars"]
    chords = section["chords"]
    melody_pool = section["melody"]
    name = section["name"]

    for bar in range(bars):
        start_time = current_bar * 4
        chord = chords[bar % len(chords)]

        # 和弦（吉他）
        for note in chord:
            midi.addNote(track, chord_ch, note, start_time, 4, 80)

        # 主旋律（鋼琴）
        for i in range(4):
            pitch = random.choice(melody_pool)
            duration = 1
            volume = 100

            # 結尾段落漸慢處理
            if name == "結尾":
                duration = 1 + (bar / bars) * 2         # 音符逐漸拉長
                volume = int(100 * (1 - bar / bars))    # 音量逐漸減弱

            midi.addNote(track, melody_ch, pitch, start_time + i, duration, volume)

        # 貝斯（低音）
        bass_note = chord[0] - 12
        midi.addNote(track, bass_ch, bass_note, start_time, 4, 70)

        # 打擊樂（結尾段落漸弱）
        drum_intensity = 1.0
        if name == "結尾":
            drum_intensity = 1 - bar / bars
        add_drums(start_time, intensity=drum_intensity)

        current_bar += 1

# 儲存 MIDI 檔案
with open("jasper_theme_story.mid", "wb") as output_file:
    midi.writeFile(output_file)