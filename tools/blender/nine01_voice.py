# Nine People, Part 1: phrase table for shvoice.py (MOD=nine01_voice python3 tools/blender/shvoice.py). A = Sam take 1, J = Sam take 2 (same voice), B = the Boss on the radio.
OUT = 'nine1'; NAME = dict(A='S', J='S', B='B')
SRC = dict(A='sam1.wav', J='sam2.wav', B='boss.wav'); PITCH = dict(A=1.05, J=1.05)
TEMPO = dict(A=1.08, J=1.12, B=1.12); RMS = dict(A=.13, J=.13, B=.13)
_S = 'highpass=f=100,equalizer=f=3200:t=q:w=1:g=2,acompressor=threshold=-22dB:ratio=3.5:attack=5:release=90:makeup=2'
EQ = dict(A=_S, J=_S, B='highpass=f=330:p=2,lowpass=f=3300:p=2,equalizer=f=1500:t=q:w=1:g=5,volume=7dB,asoftclip=type=tanh,acompressor=threshold=-20dB:ratio=4:attack=4:release=80,lowpass=f=3600')
P = [
 ('J', 'I get paid to count nine people in a painting.', 0.0, 3.08, .22), ('J', 'Tonight I lost one.', 3.75, 5.55, .28), ('B', 'Lock the doors!', 0.0, 0.82, 1.25),
 ('J', 'It was my first night as a museum guard.', 6.33, 8.2, .24),
 ('B', 'One rule.', 1.36, 2.91, .14), ('B', 'Every hour, stand on the star and count them.', 3.3, 7.04, .16), ('B', 'There must be nine.', 7.7, 9.18, .45),
 ('A', 'Midnight. Nine people. Nine chairs.', 9.15, 12.2, .16), ('A', 'Easy.', 12.7, 13.25, .40),
 ('A', "One o'clock. Nine.", 14.1, 15.4, .30), ('J', "Two o'clock. Nine.", 16.7, 18.32, .26), ('A', "I was so bored, I played football with a knight's helmet.", 17.65, 20.22, .32),
 ('J', 'And I broke the glass.', 22.35, 23.83, 1.0), ('J', 'Only the glass. The painting was fine.', 24.65, 26.32, .50),
 ('J', "Three o'clock.", 27.35, 28.35, .24), ('J', 'Eight.', 28.72, 29.48, .75), ('A', 'Boss? There were nine people in this painting.', 28.15, 31.02, .22), ('J', 'Now there are eight.', 35.0, 36.15, .50),
 ('B', 'Then one of them got out.', 9.95, 11.3, .16), ('B', 'Lock the doors!', 11.76, 12.61, .55), ('J', 'So I locked myself in.', 37.15, 38.65, .34), ('J', 'With him.', 39.82, 40.48, .60),
 ('B', 'What did he look like?', 13.05, 14.05, .30), ('A', 'Yellow cap. Round glasses.', 37.15, 38.93, .16), ('J', 'He looked scared.', 43.8, 44.77, .70),
 ('J', 'I checked under the whale.', 45.45, 46.5, .22), ('A', 'I checked inside every knight.', 42.0, 43.42, .42), ('J', 'And then I saw him.', 49.92, 51.05, .28), ('A', 'Yellow cap. Round glasses.', 45.92, 47.48, .45),
 ('A', 'I lifted my torch.', 48.22, 49.24, .30), ('A', 'He lifted his.', 49.45, 50.22, .55), ('J', 'It was a mirror.', 58.12, 59.85, .32),
 ('A', 'Nobody got out.', 52.85, 53.72, .16), ('A', 'The ninth person was me, in the glass.', 53.95, 56.1, .24), ('A', 'I laughed all the way back.', 56.5, 57.72, .55),
 ('J', 'Then I stopped.', 68.42, 69.28, .45), ('A', 'Eight people.', 60.25, 60.98, .28), ('J', 'So who was the ninth chair for?', 72.02, 73.62, .55),
 ('J', 'I read their badges.', 74.72, 76.17, .20), ('J', 'One. Two. Three. All the way to eight.', 76.75, 81.26, .28), ('J', 'They were all guards.', 82.75, 84.06, .60), ('A', 'Then I read mine.', 70.42, 71.3, 1.05),
 ('B', 'Sit down, number nine.', 14.72, 16.57, 1.9),
]
SLOW = {0: 1.14, 6: 1.0, 17: 1.0, 21: 1.0, 27: 1.0, 35: 1.0, 40: 1.0, 41: 1.0, 42: 1.0}
WET = {2: .16, 19: .16, 12: .10, 27: .10, 41: .08, 42: .22}
GAIN = {0: 2.5, 1: 2.5, 27: 3, 35: 2, 41: 0, 42: 1.5}
