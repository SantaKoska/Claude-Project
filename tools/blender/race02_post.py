# THE HUNDRED-YEAR RACE, Part 2: cards, word colours and impacts for the finishing pass (SER=race EP=2 python3 tools/blender/shpost.py).
import json, os; from race_post import WHO, KEY, pix
_L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'build', 'race2', 'timing.json')))['lines']; w = lambda i, k=0: _L[i]['words'][k][1] - .05
def config(S_, E_, DUR, C, WHITE):
    o = w(29)
    return dict(SHOUT=(), SKIP=set(), ENDAT=DUR - 1.45, ENDCARD='END OF PART 2', TITLE='THE HUNDRED-YEAR RACE', BLACK=[], ZOOM=[], WHO=WHO, KEY=KEY | {'seconds': 'red', 'four': 'red', "wasn't": 'red', 'slower': 'orange', 'morning': 'amber', 'day': 'amber', 'eat': 'red', 'sleep': 'red', 'running': 'orange'},
        CARDS=[],
        PIX=pix([(o, S_(29) + .72, .95), (S_(29) + .72, S_(29) + 1.40, .80), (S_(29) + 1.40, S_(29) + 2.08, .55), (S_(29) + 2.08, w(30), .25)]),
        IMP=[(0., .0, .04), (w(1, 5) - .1, .0, .05), (w(3), .15, .02), (w(6), .12, .02), ((S_(6) + E_(6)) / 2, .25, .05), (w(8), .12, .03), (w(9), .25, .06), (w(10), .15, .03), (w(11), .10, .03), (w(17) + .30, .25, .05), (w(18), .0, .03), (w(20), .3, .03), (w(21) + .3, .15, .04), (w(22), .3, .06), (w(23), .15, .03), (w(24), .10, .03), (o, .35, .04), (S_(29) + .72, .2, .03), (S_(29) + 1.40, .2, .03), (S_(29) + 2.08, .2, .03), (w(30), .2, .04), (w(31), .1, .03), (w(32), .1, .03), (w(33), .2, .03), (w(36), .0, .04), (w(37), .2, .06), (E_(37) + .35, .25, .04)])
