# The Boy With No Shadow EP2: phrase table for shvoice.py (EP=2). who, text, start and end in the take (s), gap after the phrase
SRC = dict(M='milo.wav', D='dax.wav', W='wick.wav', S='milo.wav')
PITCH = dict(M=.93, S=.74)      # Milo's take came out higher than in Part 1; the shadow is Milo's own whisper, lowered
P = [
 ('W', "DON'T! MOVE!", 2.26, 3.78, 1.15),
 ('M', 'I was the only kid without a shadow.', 0.0, 2.12, .20), ('M', 'Then the lights went out.', 2.58, 4.04, .22), ('M', 'And mine stood up.', 4.50, 6.36, .55),
 ('M', 'Everyone ran.', 6.80, 7.46, .22), ('M', "I didn't know what to do.", 8.00, 9.12, .16), ('M', 'So I waved.', 9.46, 10.08, .45), ('M', 'So did it.', 10.80, 11.38, .30), ('M', 'Every lamp in the city blew out.', 11.88, 13.82, .35),
 ('M', 'I stepped back.', 14.22, 14.92, .22), ('M', 'So did it.', 15.50, 15.98, .30), ('M', 'I turned to run.', 16.36, 17.02, .16), ('M', 'So did...', 17.66, 18.08, .04),
 ('W', "Boy! Don't move!", 5.62, 7.14, .14), ('W', 'Put that foot down, and the city is gone.', 8.40, 11.54, .30),
 ('M', 'It does whatever I do?', 18.76, 20.10, .25),
 ('W', "It's your shadow, boy.", 14.06, 15.70, .16), ('W', 'The day you were born, it swallowed the sun.', 16.20, 19.64, .30), ('W', 'So I lit ten thousand lamps.', 22.02, 24.40, .16), ('W', 'And it fell asleep.', 25.60, 27.54, .35),
 ('M', "Why didn't you tell me?", 20.54, 21.64, .35), ('W', 'Would you have slept?', 30.14, 31.84, .70),
 ('M', 'My leg was shaking.', 21.92, 22.92, .22), ('M', 'Then I remembered the rule.', 23.56, 24.96, .16), ('M', "If a shadow grabs yours, you can't move.", 25.36, 27.74, .28),
 ('M', 'Grab it! Everyone!', 27.96, 29.10, .08), ('M', 'Grab my shadow!', 29.40, 30.04, .30),
 ('M', "Nora's wolf.", 30.50, 31.00, .10), ('M', 'Not enough.', 31.58, 32.02, .20), ('M', "Otto's bear.", 32.60, 33.02, .10), ('M', 'Not enough.', 33.56, 34.04, .20), ('M', 'Every shadow in the city.', 34.66, 36.10, .30), ('M', 'Still not enough.', 36.76, 37.68, .40),
 ('M', 'Only one was left.', 38.42, 39.78, .30), ('D', 'Me? Have you seen the size of it?', 0.0, 2.80, .30), ('M', 'Dax. Please.', 40.34, 41.38, .45),
 ('M', 'His tiny dragon closed its eyes.', 41.98, 44.16, .20), ('M', 'And bit one toe.', 44.60, 46.02, .30), ('M', 'And I froze.', 46.54, 47.50, 1.10),
 ('W', 'Now! Light everything!', 35.20, 37.68, .30),
 ('M', 'One lamp.', 48.06, 48.62, .22), ('M', 'A hundred.', 49.10, 49.54, .22), ('M', 'Ten thousand.', 50.02, 50.58, .60), ('M', 'And my shadow fell asleep.', 51.10, 52.62, 1.00),
 ('M', 'That night, for the first time ever,', 53.00, 54.86, .10), ('M', 'I had a normal shadow.', 55.20, 56.70, .40), ('M', 'I waved.', 57.00, 57.86, .35), ('M', 'So did it.', 58.54, 59.12, .50), ('M', 'I stopped.', 59.68, 60.10, .90), ('M', "It didn't.", 60.78, 61.35, 1.00),
 ('S', "Don't move.", 62.20, 63.20, 2.2),
]
SLOW = {3: 1.0, 21: 1.05, 35: 1.0, 37: 1.0, 38: .97, 43: 1.0, 48: 1.0, 49: 1.0, 50: 1.0}
WET = {0: .26, 13: .22, 25: .22, 26: .22, 34: .14, 39: .26, 50: .34}
