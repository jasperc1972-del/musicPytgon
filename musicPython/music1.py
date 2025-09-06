from midiutil import MIDIFile

midi = MIDIFile(1)
midi.addTempo(0, 0, 120)

# 加入 C 大調和弦：C4, E4, G4
midi.addNote(0, 0, 60, 0, 1, 100)  # C4
midi.addNote(0, 0, 64, 1, 1, 100)  # E4
midi.addNote(0, 0, 67, 2, 1, 100)  # G4

with open("simple_song.mid", "wb") as output_file:
    midi.writeFile(output_file)

