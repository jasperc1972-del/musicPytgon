from midiutil import MIDIFile
import random

midi = MIDIFile(1)
track = 0
melody_channel = 0
chord_channel = 1
tempo = 120
volume = 100

midi.addTempo(track, 0, tempo)

# C 大調音階
scale = [60, 62, 64, 65, 67, 69, 71, 72]

# 和弦進行
chords = [
    [60, 64, 67],  # C
    [65, 69, 72],  # F
    [67, 71, 74],  # G
    [60, 64, 67],  # C
]

# 每小節 4 拍，共 30 小節 ≈ 60 秒
for bar in range(30):
    start_time = bar * 4

    # 加入和弦（用 chord_channel）
    chord = chords[bar % len(chords)]
    for note in chord:
        midi.addNote(track, chord_channel, note, start_time, 4, volume)

    # 加入旋律（用 melody_channel）
    for i in range(4):
        pitch = random.choice(scale)
        midi.addNote(track, melody_channel, pitch, start_time + i, 1, volume)

# 儲存檔案
with open("jasper_theme_fixed.mid", "wb") as output_file:
    midi.writeFile(output_file)