# DON'T PRESS IT, Part 3: cards, word colours and impacts for the finishing pass (SER=button EP=3 python3 tools/blender/shpost.py).
import json, os
_L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'build', 'button3', 'timing.json')))['lines']; WD = lambda i, k: _L[i]['words'][k][1]
WHO = {'T': (255, 255, 255), 'X': (255, 214, 96)}
def config(S_, E_, DUR, C, WHITE):
    a = C['amber']; w = WD; o = C['orange']
    return dict(
        SHOUT=(20,), SKIP=set(), ENDAT=DUR - 1.55, ENDCARD='THE END', TITLE="DON'T PRESS IT", BLACK=[], ZOOM=[], WHO=WHO,
        KEY={'eleven': 'orange', 'years': 'orange', 'midnight': 'red', 'until': 'red', 'rule': 'amber', 'leaks': 'teal', 'ten': 'amber', 'big': 'amber', 'nine': 'orange', "o'clock": 'orange', 'noon': 'orange', 'four': 'orange', 'treehouse': 'teal', 'fit': 'amber', 'bike': 'teal', 'already': 'amber', 'anyway': 'amber', 'girlfriend': 'red', 'everything': 'red', 'stopped': 'red', 'fix': 'amber', 'did': 'amber', 'today': 'amber', 'roof': 'teal', 'carry': 'teal', 'carried': 'teal', 'hundred': 'amber', 'six': 'amber', 'seven': 'amber', 'cheating': 'amber', 'goodnight': 'teal', 'always': 'teal', 'back': 'teal', 'counted': 'amber', 'missed': 'amber', 'one': 'amber', 'never': 'red', 'press': 'red', 'asleep': 'teal', 'rest': 'amber', 'hold': 'amber', 'charging': 'amber', 'him': 'amber', 'button': 'red', 'let': 'amber', 'go': 'amber'},
        CARDS=[('9:00', w(7, 0) - .08, w(9, 0) - .1, 340, 150, o), ('12:00', w(10, 0) - .08, w(12, 0) - .1, 340, 150, o), ('4:00', w(14, 0) - .08, w(16, 0) - .1, 340, 150, o), ('10:00', w(17, 0) - .08, w(19, 0) - .15, 340, 150, C['red']), ('“HOLD IT.”', 61.96, 62.86, 1345, 118, a)],
        IMP=[(w(2, 1) - .05, .0, .03), (w(6, 0) - .05, .15, .03), (w(7, 0) - .08, .22, .03), (w(10, 0) - .08, .22, .03), (w(14, 0) - .08, .22, .03), (w(17, 0) - .08, .12, .04), (w(18, 3) + .1, .0, .04), (w(20, 0), .0, .03), (S_(42), .12, .03), (w(42, 3) - .05, .12, .03), (w(42, 7) - .06, .12, .03), (w(43, 0) - .05, .20, .02)])
