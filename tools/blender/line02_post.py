# THE QUEUE, Part 2 (SER=line EP=2 python3 tools/blender/shpost.py).
from line_post import WHO, KEY, number
def config(S_, E_, DUR, C, WHITE):
    w = lambda i: S_(i) - .05
    return dict(SHOUT=(6, 10, 11, 13), SKIP=set(), ENDAT=DUR - 1.45, ENDCARD='END OF PART 2', TITLE='THE QUEUE', BLACK=[], ZOOM=[], WHO=WHO, KEY=KEY | {'there': 'red', 'no': 'red'}, CARDS=[],
        PIX=number([(w(7), w(8) + .85, 10000, 10000, True)]),
        IMP=[(0, .0, .03), (w(1), .10, .03), (w(6), .10, .03), (w(8), .0, .04), (E_(8) + .20, .20, .06), (w(9), .10, .0), (w(10), .15, .04), (w(11), .10, .04), (w(18), .10, .03), (w(20), .0, .03), (w(21), .12, .03), (w(26), .15, .03), (w(28), .0, .03), (w(29), .12, .03)])
