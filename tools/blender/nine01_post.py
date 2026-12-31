# Nine People, Part 1: what the finishing pass (SER=nine EP=1 python3 tools/blender/shpost.py) needs to know: cards, word colours, impacts.
WHO = {'S': (255, 255, 255), 'B': (255, 150, 120), 'G': (255, 226, 150), 'E': (140, 235, 255)}   # Sam, the Boss, the new guard, Eight
def config(S_, E_, DUR, C, WHITE):
    return dict(
        SHOUT=(2, 19), SKIP=set(), ENDAT=DUR - 1.40, ENDCARD='END OF PART 1', TITLE='NINE PEOPLE', BLACK=[], ZOOM=[], WHO=WHO,
        KEY={'nine': 'amber', 'painting': 'amber', 'lost': 'red', 'one': 'amber', 'rule': 'red', 'star': 'amber', 'count': 'amber', 'midnight': 'teal', 'easy': 'teal', "o'clock": 'teal', 'broke': 'red', 'glass': 'red', 'eight': 'red', 'out': 'red', 'locked': 'orange', 'him': 'red', 'yellow': 'amber', 'cap': 'amber', 'round': 'amber', 'glasses': 'amber', 'scared': 'red', 'whale': 'teal', 'knight': 'teal', 'mirror': 'amber', 'me': 'red', 'chair': 'red', 'badges': 'amber', 'guards': 'red', 'mine': 'red', 'down': 'red', 'football': 'orange', 'helmet': 'orange', 'ninth': 'amber', 'nobody': 'amber'},
        CARDS=[('THREE HOURS EARLIER', E_(2) + .16, S_(3) - .10, 600, 122, WHITE)],
        IMP=[(S_(2) - .05, .25, .04), (E_(2) + .12, .8, .02), (S_(5) + 1.54, .15, .03), (S_(12) + .82, .55, .05), (S_(19) - .05, .25, .04), (S_(20) + .15, .0, .04), (S_(20) + .60, .0, .04), (S_(20) + 1.04, .0, .04), (S_(20) + 1.52, .0, .05), (S_(42) + 1.15, .0, .03)])
