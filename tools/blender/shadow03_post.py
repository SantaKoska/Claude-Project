# The Boy Who Broke the Night, Part 3: what the finishing pass (EP=3 python3 tools/blender/shpost.py) needs to know: cards, word colours, impacts.
def config(S_, E_, DUR, C, WHITE):
    return dict(
        SHOUT=(0, 22, 29, 31), SKIP={11, 13, 16}, ENDAT=DUR - 1.45, ENDCARD='THE END?', BLACK=[],
        KEY={'bigger': 'amber', 'without': 'red', 'lamps': 'amber', 'lamp': 'amber', 'someone': 'violet', 'small': 'violet', 'hunted': 'red', 'snacks': 'violet', 'nothing': 'red', 'tired': 'violet', 'one': 'amber', 'left': 'amber', 'hold': 'red', 'eyes': 'amber', 'woke': 'amber', 'hand': 'red', 'me': 'red', 'every': 'violet', 'copy': 'amber', 'copied': 'red', 'off': 'amber', 'asked': 'amber', "didn't": 'amber', 'sat': 'amber', 'home': 'amber', 'smaller': 'violet', 'size': 'amber', 'shadow': 'amber', 'tiny': 'violet', 'why': 'amber', 'yours': 'amber', 'only': 'red'},
        CARDS=[('THREE NIGHTS EARLIER', 2.08, 2.98, 600, 122, WHITE), ('NIGHT 1', S_(11) - .04, S_(12) - .06, 430, 120, C['teal']), ('NIGHT 2', S_(13) - .04, S_(14) - .06, 430, 120, C['orange']), ('NIGHT 3', S_(16) - .04, S_(17) - .1, 430, 120, C['violet'])],
        # (time, flash, zoom blur)
        IMP=[(.05, .35, .03), (.83, .25, .03), (2.04, 1., .03), (15.25, .25, .03), (22.25, .0, .03), (23.82, .0, .03), (25.12, .0, .02), (36.71, .5, .04), (38.96, .55, .05), (41.54, .3, .05), (42.04, .15, .03), (47.46, .2, .04), (48.62, .25, .05), (60.90, .15, .04), (77.55, .2, .02), (82.05, .2, .02), (84.32, .25, .03)])
