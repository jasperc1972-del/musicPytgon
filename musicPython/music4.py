from midiutil import MIDIFile
import random

# 初始化 MIDI
midi = MIDIFile(1)
track = 0
tempo = 120
midi.addTempo(track, 0, tempo)

# 樂器設定（通道）
melody_ch = 0
chord_ch = 1
bass_ch = 2
drum_ch = 9  # 打擊樂固定在通道 9

# 樂器音色（可在 DAW 中調整）
midi.addProgramChange(track, melody_ch, 0, 0)   # 鋼琴
midi.addProgramChange(track, chord_ch, 0, 24)   # 吉他
midi.addProgramChange(track, bass_ch, 0, 33)    # 電貝斯

# 音階與和弦
scale = [60, 62, 64, 65, 67, 69, 71, 72]  # C 大調
melody_high = [72, 74, 76, 77, 79]        # 高音旋律
bass_notes = [36, 38, 40, 41]             # 低音貝斯

# 段落設計
sections = {
    "A": {"bars": 15, "chords": [[60, 64, 67]], "melody": scale},
    "B": {"bars": 25, "chords": [[60, 64, 67], [65, 69, 72], [67, 71, 74]], "melody": melody_high},
    "C": {"bars": 40, "chords": [[69, 72, 76], [62, 65, 69], [67, 71, 74]], "melody": scale},
    "A'": {"bars": 20, "chords": [[60, 64, 67]], "melody": scale}
}

# 打擊樂模式
def add_drums(start):
    midi.addNote(track, drum_ch, 36, start, 0.5, 100)  # Bass drum
    midi.addNote(track, drum_ch, 42, start + 1, 0.5, 80)  # Hi-hat
    midi.addNote(track, drum_ch, 38, start + 2, 0.5, 90)  # Snare
    midi.addNote(track, drum_ch, 42, start + 3, 0.5, 80)  # Hi-hat

# 建構音樂
current_bar = 0
for section_name, section in sections.items():
    bars = section["bars"]
    chords = section["chords"]
    melody_pool = section["melody"]

    for bar in range(bars):
        start_time = current_bar * 4
        chord = chords[bar % len(chords)]

        # 和弦（吉他）
        for note in chord:
            midi.addNote(track, chord_ch, note, start_time, 4, 80)

        # 主旋律（鋼琴）
        for i in range(4):
            pitch = random.choice(melody_pool)
            midi.addNote(track, melody_ch, pitch, start_time + i, 1, 100)

        # 貝斯（低音）
        bass_note = chord[0] - 12
        midi.addNote(track, bass_ch, bass_note, start_time, 4, 70)

        # 打擊樂
        add_drums(start_time)

        current_bar += 1

# 儲存 MIDI 檔案
with open("jasper_theme_final.mid", "wb") as output_file:
    midi.writeFile(output_file)