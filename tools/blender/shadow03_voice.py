# The Boy Who Broke the Night, Part 3 (Final): phrase table for shvoice.py (EP=3). who, text, start and end in the take (s), gap after the phrase
SRC = dict(M='milo.wav', D='dax.wav', W='wick.wav', S='milo.wav')
PITCH = dict(M=.955, D=.93, S=.74)      # Milo and Dax sit where they were in Part 1; the shadow is Milo's own whisper, lowered
P = [
 ('D', 'Show me your face!', 0.0, 2.28, 1.20),
 ('M', 'My shadow is bigger than this city.', 0.0, 2.42, .20), ('M', 'And it had started moving without me.', 2.96, 4.92, .40), ('M', 'Then the lamps began to go out.', 5.86, 7.44, .16), ('M', 'One street, every night.', 7.94, 9.74, .35),
 ('W', 'Someone is doing this.', 0.0, 2.80, .16), ('W', 'Someone small.', 3.62, 5.50, .40),
 ('M', 'So we hunted.', 10.56, 11.30, .20), ('M', "Nora's wolf took the roofs.", 11.88, 13.26, .10), ('M', "Otto's bear took the bridge.", 13.70, 15.12, .14), ('M', 'And Dax brought snacks.', 15.50, 17.06, .60),
 ('M', 'Night one.', 17.82, 18.40, .12), ('M', 'Nothing.', 18.88, 19.16, .30), ('M', 'Night two.', 19.82, 20.46, .12), ('M', 'Nothing.', 20.93, 21.33, .35), ('M', 'And every morning, I was so tired.', 22.03, 24.48, .55),
 ('M', 'Night three.', 25.40, 26.06, .18), ('M', 'One lamp left.', 26.65, 27.67, .40), ('W', 'If it goes out, boy,', 6.75, 8.60, .06), ('W', 'nothing can hold it.', 9.01, 10.48, .45),
 ('M', 'I closed my eyes.', 28.13, 29.22, .22), ('M', 'Just for a second.', 29.36, 30.46, 1.05), ('D', 'Show me your face!', 0.0, 2.28, .35),
 ('M', 'And I woke up.', 31.11, 31.88, .35), ('M', 'My hand was on the lamp.', 32.41, 33.79, .55), ('M', 'It was me.', 34.33, 35.13, .22), ('M', 'Every night.', 35.56, 36.39, .35), ('M', 'It used to copy me.', 37.15, 38.26, .20), ('M', 'Now I copied it.', 38.73, 39.81, .50),
 ('M', 'What do you want?!', 40.57, 41.60, .70), ('S', 'Turn it off.', 63.01, 63.92, .45), ('W', "Don't!", 11.23, 12.30, .30),
 ('M', 'But in twelve years, nobody had ever asked it.', 42.64, 45.28, .28), ('M', 'So I did.', 45.66, 46.37, .32), ('M', 'And I turned it off.', 46.75, 47.74, 1.50),
 ('M', "It didn't eat the city.", 48.70, 49.72, .55), ('M', 'It sat down.', 50.27, 51.18, .60), ('S', 'Your lamps kept me away.', 65.07, 66.78, .25), ('S', 'I only wanted to come home.', 67.47, 69.10, .70),
 ('M', 'It got smaller.', 51.84, 52.91, .16), ('M', 'And smaller.', 53.28, 54.06, .16), ('M', 'Until it was just my size.', 54.59, 56.40, .75), ('M', 'In the morning, I had a shadow.', 57.19, 59.04, .35),
 ('D', "That's it?", 3.38, 3.89, .20), ('D', "It's tiny!", 4.55, 5.60, .70), ('M', 'So why do you still light the lamps?', 59.96, 61.99, .45), ('W', 'Who told you yours was the only one?', 13.11, 17.26, 2.8),
]
SLOW = {0: 1.22, 5: 1.35, 6: 1.3, 22: 1.22, 21: 1.0, 24: 1.0, 25: 1.0, 26: 1.0, 34: 1.0, 35: 1.0, 36: 1.0, 41: 1.0, 42: 1.0, 46: 1.2}
WET = {0: .24, 22: .24, 29: .26, 30: .40, 31: .26, 34: .14, 37: .34, 38: .34, 46: .16}
