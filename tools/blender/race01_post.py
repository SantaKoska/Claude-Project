# THE HUNDRED-YEAR RACE, Part 1: cards, word colours and impacts for the finishing pass (SER=race EP=1 python3 tools/blender/shpost.py).
import json, os; from race_post import WHO, KEY, pix
_L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'build', 'race1', 'timing.json')))['lines']; w = lambda i, k=0: _L[i]['words'][k][1] - .05
def config(S_, E_, DUR, C, WHITE):
    return dict(SHOUT=(11, 12, 14, 16, 26, 27), SKIP=set(), ENDAT=DUR - 1.55, ENDCARD='END OF PART 1', TITLE='THE HUNDRED-YEAR RACE', BLACK=[], ZOOM=[], WHO=WHO, KEY=KEY,
        CARDS=[('THAT MORNING', E_(1) + .16, w(2) - .02, 560, 118, C['amber'])],
        PIX=pix([(w(3), w(4), .95), (w(4), w(5), .55), (w(5), w(6), .18)]),
        IMP=[(0., .0, .04), (w(1) + .50, .0, .05), (E_(1) + .02, .95, .05), (w(3), .22, .03), (w(4), .22, .03), (w(5), .22, .03), (w(6), .22, .03), (w(11), .15, .04), (w(12), .30, .05), (w(14), .15, .05), (w(16) + .25, .0, .03), (w(17), .25, .06), (w(18), .2, .04), (w(19) + .20, .35, .04), (w(20), .25, .05), (w(21), .15, .02), (w(22), .2, .05), (w(23), .15, .04), (w(24), .15, .04), (w(25), .15, .04), (w(26), .0, .05), (w(27), .0, .05), (w(28) + .42, .15, .03), (w(38), .2, .07), (w(43) + 1.0, .25, .03), (w(44), .5, .03), (w(45), .0, .03), (w(46), .0, .03)])
