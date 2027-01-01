# DON'T PRESS IT, Part 1: what the finishing pass (SER=button EP=1 python3 tools/blender/shpost.py) needs to know: cards, word colours, impacts, the television switching off.
import json, os
from buttonfx import tvoff
_L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'build', 'button1', 'timing.json')))['lines']; WD = lambda i, k: _L[i]['words'][k][1]
PRESS = WD(35, 2) + .02; OFF = PRESS + .52
WHO = {'T': (255, 255, 255), 'M': (255, 214, 96)}
def config(S_, E_, DUR, C, WHITE):
    a = C['amber']
    return dict(
        SHOUT=(11, 12, 26, 27, 32), SKIP={5, 9, 13}, ENDAT=DUR - 1.40, ENDCARD='END OF PART 1', TITLE="DON'T PRESS IT", BLACK=[], ZOOM=[], WHO=WHO, PIX=lambda im, t: tvoff(im, t - OFF),
        KEY={'button': 'red', 'back': 'amber', 'never': 'red', 'press': 'red', 'asleep': 'teal', 'why': 'amber', 'worked': 'amber', 'robot': 'teal', 'night': 'teal', 'shuts': 'teal', 'down': 'teal', 'ten': 'amber', 'hours': 'amber', 'sleep': 'amber', 'leaks': 'teal', 'fill': 'orange', 'up': 'orange', 'three': 'orange', 'times': 'orange', 'day': 'orange', 'upgrade': 'teal', 'taller': 'orange', 'ages': 'amber', 'best': 'amber', 'world': 'amber', 'roof': 'teal', 'count': 'amber', 'stars': 'amber', 'brand': 'amber', 'new': 'amber', 'tuesday': 'red', 'told': 'red', 'him': 'red', 'ear': 'orange', 'off': 'orange', 'again': 'amber', 'fine': 'red', 'then': 'red', 'grandad': 'amber', 'dare': 'red', 'pressed': 'red', 'funny': 'amber', 'toby': 'teal'},
        CARDS=[('PROOF 1', S_(5) - .04, E_(5) + .75, 340, 132, a), ('PROOF 2', S_(9) - .04, E_(9) + .08, 340, 132, a), ('PROOF 3', S_(13) - .04, E_(13) + .08, 340, 132, a), ('AGE 6', S_(17) - .04, S_(18) - .05, 340, 120, C['teal']), ('AGE 7', S_(18) - .04, S_(19) - .05, 340, 120, C['teal']), ('AGE 8', S_(19) - .04, S_(20) - .05, 340, 120, C['teal'])],
        IMP=[(S_(5) - .04, .22, .03), (S_(9) - .04, .18, .03), (S_(9) + .25, .0, .03), (S_(13) - .04, .18, .03), (S_(13) + .12, .0, .04), (S_(17) - .05, .25, .04), (S_(18) - .05, .25, .04), (S_(19) - .05, .25, .04), (34.25, .12, .02), (S_(26) - .03, .0, .05), (S_(27) + .02, .0, .05), (WD(28, 6) - .02, .2, .05), (S_(32), .0, .04), (PRESS, .45, .06)])
