# DON'T PRESS IT, Part 2: cards, word colours and impacts for the finishing pass (SER=button EP=2 python3 tools/blender/shpost.py).
import json, os
_L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'build', 'button2', 'timing.json')))['lines']; WD = lambda i, k: _L[i]['words'][k][1]
WHO = {'T': (255, 255, 255), 'X': (255, 214, 96)}; T27 = WD(27, 0) - .05; N27 = (WD(28, 0) - .12 - T27) / 5
def config(S_, E_, DUR, C, WHITE):
    a = C['amber']; w = WD
    return dict(
        SHOUT=(29, 30, 31, 32), SKIP=set(), ENDAT=DUR - 1.40, ENDCARD='END OF PART 2', TITLE="DON'T PRESS IT", BLACK=[], ZOOM=[], WHO=WHO,
        KEY={'blinked': 'teal', 'eleven': 'orange', 'years': 'orange', 'older': 'orange', 'eight': 'amber', 'teeth': 'amber', 'toby': 'teal', 'leaking': 'teal', 'who': 'red', 'night': 'teal', 'counted': 'amber', 'stars': 'amber', 'cheated': 'amber', 'max': 'amber', 'up': 'orange', "hadn't": 'red', 'moved': 'red', 'never': 'red', 'oh': 'red', 'me': 'red', 'robot': 'teal', 'big': 'amber', 'brother': 'amber', 'one': 'amber', 'button': 'red', 'off': 'red', 'dared': 'red', 'screwdriver': 'amber', 'wrong': 'red', 'four': 'orange', 'thousand': 'orange', 'times': 'orange', 'right': 'amber', 'clock': 'red', 'long': 'amber', 'midnight': 'red', 'until': 'red'},
        CARDS=[('PROOF 1', w(15, 0) - .05, w(16, 0) - .05, 340, 132, a), ('PROOF 2', w(16, 0) - .02, w(17, 0) - .05, 340, 132, a), ('PROOF 3', w(17, 0) - .02, E_(17) + .25, 340, 132, a)] + [('AGE %d' % g, T27 + i * N27, T27 + (i + 1) * N27 - .01, 340, 120, C['teal']) for i, g in enumerate((8, 11, 14, 17, 19))],
        IMP=[(.0, .0, .03), (S_(1) - .02, .22, .05), (w(3, 0) - .05, .18, .03), (w(6, 0) - .05, .15, .03), (w(7, 0) - .05, .0, .04), (w(9, 0) - .05, .15, .02), (w(15, 0) - .05, .18, .03), (w(16, 0) - .05, .18, .03), (w(17, 0) - .05, .18, .03), (S_(18) + .47, .12, .04), (w(23, 0) + .75, .30, .05), *[(T27 + i * N27, .16, .04) for i in range(5)], (w(29, 0) - .05, .22, .03), (w(30, 0) - .05, .15, .03), (w(31, 0) - .05, .15, .03), (w(32, 0) - .05, .15, .03), (w(33, 4) - .1, .0, .05), (w(36, 0) - .02, .0, .05)])
