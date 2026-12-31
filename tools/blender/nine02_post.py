# Nine People, Part 2: what the finishing pass (SER=nine EP=2 python3 tools/blender/shpost.py) needs to know: cards, word colours, impacts.
WHO = {'S': (255, 255, 255), 'B': (255, 150, 120), 'G': (255, 226, 150), 'E': (140, 235, 255)}   # Sam, the Boss, the new guard, Eight
def config(S_, E_, DUR, C, WHITE):
    return dict(
        SHOUT=(2, 18), SKIP=set(), ENDAT=DUR - 1.40, ENDCARD='END OF PART 2', TITLE='NINE PEOPLE', BLACK=[], ZOOM=[], WHO=WHO,
        KEY={'broke': 'red', 'painting': 'amber', 'eight': 'red', 'out': 'orange', 'ninth': 'amber', 'free': 'amber', 'him': 'red', 'in': 'red', 'doors': 'orange', 'locked': 'orange', 'me': 'red', 'shortcut': 'orange', 'paintings': 'amber', 'snowstorm': 'teal', 'sea': 'teal', 'lunch': 'amber', 'whale': 'teal', 'you': 'red', 'tuesday': 'amber', 'keeps': 'red', 'count': 'amber', 'yourself': 'red', 'sunrise': 'amber', 'belong': 'red', 'door': 'amber', 'six': 'red', 'good': 'teal', 'fifth': 'amber', 'four': 'red', 'first': 'amber', 'street': 'teal', 'air': 'teal', 'nobody': 'red', 'moving': 'red', 'pigeon': 'amber', 'sky': 'teal', 'fingers': 'red', 'sorry': 'red', 'table': 'amber', 'chairs': 'amber', 'empty': 'red', 'nine': 'amber', 'guard': 'orange', 'star': 'amber', 'easy': 'teal', 'us': 'red'},
        CARDS=[],
        IMP=[(S_(2) - .05, .25, .04), (S_(4), .45, .05), (10.02, 0, .04), (10.50, 0, .04), (11.04, 0, .04), (11.50, 0, .05), (35.84, .2, .04), (37.28, .35, .05), (S_(32) + .52, 0, .03), (58.43, .15, .04), (69.35, .0, .04)])
