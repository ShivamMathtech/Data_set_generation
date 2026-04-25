
GREEK_LOWER = [
r'\alpha', r'\beta', r'\gamma', r'\delta',
r'\epsilon', r'\varepsilon',
r'\zeta', r'\eta',
r'\theta', r'\vartheta',
r'\iota', r'\kappa', r'\varkappa',
r'\lambda', r'\mu', r'\nu', r'\xi',
r'\pi', r'\varpi',
r'\rho', r'\varrho',
r'\sigma', r'\varsigma',
r'\tau', r'\upsilon',
r'\phi', r'\varphi',
r'\chi', r'\psi', r'\omega',
r'\digamma'
]

GREEK_UPPER = [
r'\Gamma', r'\Delta', r'\Theta',
r'\Lambda', r'\Xi', r'\Pi',
r'\Sigma', r'\Upsilon',
r'\Phi', r'\Psi', r'\Omega',
r'\varGamma', r'\varDelta', r'\varTheta',
r'\varLambda', r'\varXi', r'\varPi',
r'\varSigma', r'\varUpsilon',
r'\varPhi', r'\varPsi', r'\varOmega'
]

HEBREW = [
r'\aleph', r'\beth', r'\gimel', r'\daleth'
]

# =========================================
# ⚖️ BINARY RELATIONS (FULL)
# =========================================
RELATIONS = [
'<', '>', '=', ':',
r'\in', r'\ni', r'\owns',
r'\leq', r'\le', r'\geq', r'\ge',
r'\ll', r'\gg',
r'\prec', r'\succ',
r'\preceq', r'\succeq',
r'\sim', r'\approx', r'\simeq',
r'\cong', r'\equiv', r'\doteq',
r'\subset', r'\supset',
r'\subseteq', r'\supseteq',
r'\sqsubseteq', r'\sqsupseteq',
r'\perp', r'\parallel',
r'\mid', r'\models',
r'\vdash', r'\dashv',
r'\propto', r'\asymp',
r'\bowtie', r'\Join',
r'\smile', r'\frown'
]

RELATIONS_EXT = [
r'\leqq', r'\geqq',
r'\leqslant', r'\geqslant',
r'\eqslantless', r'\eqslantgtr',
r'\lesssim', r'\gtrsim',
r'\lessapprox', r'\gtrapprox',
r'\approxeq',
r'\lessdot', r'\gtrdot',
r'\lll', r'\ggg',
r'\lessgtr', r'\gtrless',
r'\lesseqgtr', r'\gtreqless',
r'\lesseqqgtr', r'\gtreqqless',
r'\doteqdot', r'\eqcirc',
r'\circeq', r'\triangleq',
r'\risingdotseq', r'\fallingdotseq',
r'\backsim', r'\thicksim',
r'\backsimeq', r'\thickapprox',
r'\preccurlyeq', r'\succcurlyeq',
r'\curlyeqprec', r'\curlyeqsucc',
r'\precsim', r'\succsim',
r'\precapprox', r'\succapprox',
r'\subseteqq', r'\supseteqq',
r'\Subset', r'\Supset',
r'\vartriangleleft', r'\vartriangleright',
r'\trianglelefteq', r'\trianglerighteq',
r'\vDash', r'\Vdash', r'\Vvdash',
r'\smallsmile', r'\smallfrown',
r'\shortmid', r'\shortparallel',
r'\bumpeq', r'\Bumpeq',
r'\between', r'\pitchfork',
r'\varpropto', r'\backepsilon',
r'\blacktriangleleft', r'\blacktriangleright',
r'\therefore', r'\because'
]

NEGATED_RELATIONS = [
r'\neq', r'\ne', r'\notin',
r'\nless', r'\ngtr',
r'\nleq', r'\ngeq',
r'\nleqslant', r'\ngeqslant',
r'\nleqq', r'\ngeqq',
r'\lneq', r'\gneq',
r'\lneqq', r'\gneqq',
r'\lnsim', r'\gnsim',
r'\lnapprox', r'\gnapprox',
r'\nprec', r'\nsucc',
r'\npreceq', r'\nsucceq',
r'\precneqq', r'\succneqq',
r'\precnsim', r'\succnsim',
r'\precnapprox', r'\succnapprox',
r'\nsim', r'\ncong',
r'\nmid', r'\nparallel',
r'\nvdash', r'\nvDash',
r'\nVdash', r'\nVDash',
r'\ntriangleleft', r'\ntriangleright',
r'\ntrianglelefteq', r'\ntrianglerighteq',
r'\nsubseteq', r'\nsupseteq',
r'\nsubseteqq', r'\nsupseteqq',
r'\subsetneq', r'\supsetneq',
r'\varsubsetneq', r'\varsupsetneq',
r'\subsetneqq', r'\supsetneqq',
r'\varsubsetneqq', r'\varsupsetneqq'
]

# =========================================
# ➕ BINARY OPERATIONS
# =========================================
BINARY_OPS = [
'+', '-', r'\pm', r'\mp',
r'\times', r'\cdot',
r'\circ', r'\bigcirc',
r'\div', r'\bmod',
r'\cap', r'\cup',
r'\sqcap', r'\sqcup',
r'\wedge', r'\land',
r'\vee', r'\lor',
r'\triangleleft', r'\triangleright',
r'\bigtriangleup', r'\bigtriangledown',
r'\oplus', r'\ominus',
r'\otimes', r'\oslash',
r'\odot', r'\bullet',
r'\dagger', r'\ddagger',
r'\setminus', r'\smallsetminus',
r'\wr', r'\amalg',
r'\ast', r'\star', r'\diamond',
r'\lhd', r'\rhd', r'\unlhd', r'\unrhd',
r'\dotplus', r'\centerdot',
r'\ltimes', r'\rtimes',
r'\leftthreetimes', r'\rightthreetimes',
r'\circleddash', r'\uplus',
r'\barwedge', r'\doublebarwedge',
r'\curlywedge', r'\curlyvee',
r'\veebar', r'\intercal',
r'\Cap', r'\Cup',
r'\circledast', r'\circledcirc',
r'\boxminus', r'\boxtimes',
r'\boxdot', r'\boxplus',
r'\divideontimes', r'\vartriangle',
r'\And'
]

# =========================================
# ➡️ ARROWS (FULL)
# =========================================
ARROWS = [
r'\leftarrow', r'\rightarrow', r'\to',
r'\longleftarrow', r'\longrightarrow',
r'\Leftarrow', r'\Rightarrow',
r'\Longleftarrow', r'\Longrightarrow',
r'\leftrightarrow', r'\longleftrightarrow',
r'\Leftrightarrow', r'\Longleftrightarrow',
r'\uparrow', r'\downarrow',
r'\Uparrow', r'\Downarrow',
r'\updownarrow', r'\Updownarrow',
r'\nearrow', r'\searrow',
r'\swarrow', r'\nwarrow',
r'\iff', r'\mapstochar',
r'\mapsto', r'\longmapsto',
r'\hookleftarrow', r'\hookrightarrow',
r'\leftharpoonup', r'\rightharpoonup',
r'\leftharpoondown', r'\rightharpoondown',
r'\leadsto',
r'\twoheadleftarrow', r'\twoheadrightarrow',
r'\leftarrowtail', r'\rightarrowtail',
r'\looparrowleft', r'\looparrowright',
r'\curvearrowleft', r'\curvearrowright',
r'\circlearrowleft', r'\circlearrowright',
r'\leftrightharpoons', r'\rightleftharpoons',
r'\multimap',
r'\nleftarrow', r'\nrightarrow',
r'\nLeftarrow', r'\nRightarrow',
r'\nleftrightarrow', r'\nLeftrightarrow'
]

# =========================================
# 🔣 MISC
# =========================================
MISC = [
r'\hbar', r'\ell', r'\imath', r'\jmath',
r'\wp', r'\partial',
r'\Re', r'\Im',
r'\infty', r'\prime',
r'\emptyset', r'\varnothing',
r'\forall', r'\exists', r'\nexists',
r'\smallint',
r'\top', r'\bot',
r'\P', r'\S',
r'\flat', r'\natural', r'\sharp',
r'\angle',
r'\clubsuit', r'\diamondsuit',
r'\heartsuit', r'\spadesuit',
r'\surd',
r'\nabla',
r'\pounds',
r'\neg', r'\lnot',
r'\Box', r'\Diamond',
r'\mho', r'\complement',
r'\triangle', r'\square',
r'\lozenge', r'\blacklozenge'
]

# =========================================
# 🧱 DELIMITERS
# =========================================
DELIMITERS = [
'(', ')', '[', ']',
'{', '}', '/',
r'\langle', r'\rangle',
'|', r'\|',
r'\lfloor', r'\rfloor',
r'\lceil', r'\rceil',
r'\ulcorner', r'\urcorner',
r'\llcorner', r'\lrcorner'
]

# =========================================
# 📐 OPERATORS
# =========================================
OPERATORS = [
r'\sin', r'\cos', r'\tan',
r'\cot', r'\sec', r'\csc',
r'\arcsin', r'\arccos', r'\arctan',
r'\sinh', r'\cosh', r'\tanh',
r'\log', r'\ln', r'\exp',
r'\dim', r'\ker', r'\hom',
r'\arg', r'\deg',
r'\lim', r'\limsup', r'\liminf',
r'\max', r'\min',
r'\sup', r'\inf',
r'\det', r'\gcd', r'\Pr',
r'\injlim', r'\projlim',
r'\varliminf', r'\varlimsup',
r'\varinjlim', r'\varprojlim'
]

# =========================================
# 🔢 LARGE OPERATORS
# =========================================
LARGE_OPS = [
r'\sum', r'\prod', r'\coprod',
r'\bigcap', r'\bigcup',
r'\bigwedge', r'\bigvee',
r'\bigsqcup', r'\biguplus',
r'\bigotimes', r'\bigoplus',
r'\bigodot'
]

# =========================================
# ∫ INTEGRALS
# =========================================
INTEGRALS = [
r'\int', r'\oint', r'\iint',
r'\iiint', r'\iiiint', r'\idotsint'
]

# =========================================
# 🎨 ACCENTS + FONTS
# =========================================
ACCENTS = [
r'\acute', r'\bar', r'\breve',
r'\check', r'\dot', r'\ddot',
r'\dddot', r'\ddddot',
r'\grave', r'\hat', r'\widehat',
r'\mathring', r'\tilde', r'\widetilde',
r'\vec'
]

FONTS = [
r'\mathbf', r'\mathcal', r'\mathit',
r'\mathnormal', r'\mathrm',
r'\mathsf', r'\mathtt',
r'\boldsymbol', r'\mathbb',
r'\mathfrak', r'\mathscr'
]

# =========================================
# 📏 SPACING
# =========================================
SPACING = [
r'\,', r'\:', r'\;',
r'\quad', r'\qquad',
r'\!', r'\negthinspace',
r'\negmedspace', r'\negthickspace'
]

# =========================================
# 🔤 TEXT SYMBOLS
# =========================================
TEXT = [
r'\&', r'\%', r'\$', r'\#', r'\_',
r'\textbackslash', r'\textbar',
r'\textemdash', r'\textendash',
r'\textquotedblleft', r'\textquotedblright',
r'\textquoteleft', r'\textquoteright',
r'\textregistered', r'\texttrademark',
r'\textbullet', r'\textcircled',
r'\textasciitilde', r'\textasciicircum',
r'\textless', r'\textgreater'
]

# =========================================
# 🔥 MASTER
# =========================================
ALL_SYMBOLS = (
    GREEK_LOWER + GREEK_UPPER + HEBREW +
    RELATIONS + RELATIONS_EXT + NEGATED_RELATIONS +
    BINARY_OPS +
    ARROWS +
    MISC +
    DELIMITERS +
    OPERATORS +
    LARGE_OPS +
    INTEGRALS +
    ACCENTS + FONTS +
    SPACING +
    TEXT
) 