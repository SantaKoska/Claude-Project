# THE QUEUE, Part 3 (SER=line EP=3 python3 tools/blender/shpost.py).
from line_post import WHO, KEY, number
def config(S_, E_, DUR, C, WHITE):
    w = lambda i: S_(i) - .05
    return dict(SHOUT=(6, 13, 14), SKIP=set(), ENDAT=DUR - 1.55, ENDCARD='THE END?', TITLE='THE QUEUE', BLACK=[], ZOOM=[], WHO=WHO, KEY=KEY | {'no': 'red', 'next': 'amber', 'me': 'amber', 'always': 'amber', 'together': 'amber'}, CARDS=[('100 YEARS AGO', w(2), E_(2) + .1, 340, 118, C['amber'])],
        PIX=number([(w(3), w(4), 2, 2, False), (w(4), w(5) - .03, 3, 10000, False)]),
        IMP=[(0, .0, .03), (w(2), .20, .03), (w(5), .15, .03), (w(6), .12, .05), (w(7), .12, .03), (w(8), .12, .03), (_m(S_, E_, 11, .52), .15, .03), (w(13), .10, .05), (w(14), .0, .04), (w(21), .15, .03), (w(22), .12, .0), (w(23), .15, .03), (w(30), .15, .05), (w(31), .15, .03), (w(32), .12, .0), (w(33), .15, .04), (w(35), .0, .05)])
def _m(S_, E_, i, k): return S_(i) + k * (E_(i) - S_(i))
