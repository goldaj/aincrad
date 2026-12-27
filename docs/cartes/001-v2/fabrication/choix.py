"""Une seule implantation sur la carte. Les registres complets demeurent séparés."""
from copy import deepcopy


def pour_lecture(corpus):
    plan = deepcopy(corpus)
    for k in ('ecarts', 'signaux'):
        plan.pop(k)
    # Repères de consultation du registre principal. Un seul sens est représenté.
    lieux = plan['lieux']
    for q in lieux:
        q.pop('ecarts')
    for q in plan['noms'].values():
        q.pop('ecarts')
    plan['noms']['cite']['situation_et_limite'] = 'Pointe sud. Le tracé retient la proportion traduite de SAO 1.'
    plan['noms']['medai']['situation_et_limite'] = 'Village des hauteurs sur la voie orientale des ruines.'
    plan['noms']['rezeru']['situation_et_limite'] = 'Le livret traduit situe le village près du bord, au sud-ouest du bois d’Horunka.'
    listes = {k for q in lieux for k in q['fans']}
    mesures = {k for q in lieux for k in q['cotes']}
    plan['cotes'] = {k: v for k, v in plan['cotes'].items() if k in mesures}
    for cote in plan['cotes'].values():
        cote.pop('comparaisons')
    # Conserver le motif et les auteurs effectivement empruntés, sans recopier
    # les propositions concurrentes ni les tracés rejetés dans le lecteur.
    emprunts = {
        'F001': ('Escarpement et franchissements', 'Le croquis japonais retenu est la révision 4. La grotte est à l’ouest, le canyon au milieu et les ruines à l’est. La rupture de pente est distincte du plateau supérieur.', 'WM14 W1'),
        'F003': ('Six lacs et un port', 'Deux étangs complètent les grandes cuvettes. Le port de pêche se trouve sur la rive ouest du grand lac. Un chemin secondaire descend au quai.', 'FWAN FWANL FWANM FWANA'),
        'F004': ('Traverse des herbages', 'Une piste relie la sortie occidentale à la route des hauteurs. Une fourche dessert les bois et le secteur lacustre.', 'FWAN FWANH FWANT FWANB'),
        'F005': ('Cabane de pêche', 'Le petit édifice de pêche en retrait de la route est transposé à la corniche du lac du sud-ouest.', 'FVI FVIC'),
        'F006': ('Canal du square', 'L’eau claire, les plantations en carré et les petits tabliers inspirent le canal de la Cité.', 'FVIT FVI FVIC')
    }
    assert listes == emprunts.keys()
    plan['fans'] = {k: dict(id=k, support=plan['fans'][k]['support'],
                    auteur_ou_collectif=plan['fans'][k]['auteur_ou_collectif'],
                    secteur=titre, lecture_du_support=motif, sources_fans=refs)
                    for k, (titre, motif, refs) in emprunts.items()}

    # Les numéros L sont ceux du registre. Garder les indices stables même si un
    # passage est écarté de l'interface. L132 documente les graphies des lecteurs.
    ids = {n for q in lieux for n in q['preuves']} | {132,133,134,135,136,137}
    assert ids.isdisjoint([20,54,60,76,88,96,97])
    liste = plan['lectures']
    plan['lectures'] = [x if n in ids else None for n, x in enumerate(liste,1)]
    # Plusieurs fiches documentaires rapprochent deux versions dans une même
    # observation. Ne présenter que le passage ou le motif utilisé sur ce plan.
    liste[2]['repere'] = 'SAO 1 · fin du chapitre 3, début du fascicule japonais 11. PDF p. 56. Le Premier Jour donne le nom.'
    liste[21].update(repere='Rosée matinale §2465, 2516 et 2518–2519.', sources='T2')
    liste[24]['repere'] = 'Rosée matinale §1962–1963, 1986 et 2176. F2 p. 209–211 et 230.'
    liste[30]['repere'] = 'Rosée matinale · T2 §2384, 2393–2401 et F2 p. 253–254. Direction du mouvement à contrôler en japonais.'
    liste[41]['repere'] = 'S §53–55, 730–731, 751–755, 1035 et 1101–1107. G1 §740–744, 1011 et 1079–1080.'
    liste[23].update(constat='Les traductions de SAO 1 indiquent que la Cité du Départ occupe environ un cinquième du plateau. Cette proportion reste à contrôler dans le japonais du même passage.',
                     repere='SAO 1 · T1 §511, V5 p. 36, F1 p. 59. Passage sur les cinq mille résidents.',
                     sources='T1 V5 F1 EN1A ZN1A')
    liste[31].update(constat='La prairie mène aux bois au nord-ouest et à une zone lacustre au nord-est. Plus loin viennent vallées, reliefs et ruines.',
                     repere='Progressive 1, Aria §128–131. Paysages autour de la Cité.',sources='EXP3')
    for n, k in enumerate(emprunts,133):
        titre,motif,refs=emprunts[k]
        liste[n-1].update(constat=motif, repere=plan['fans'][k]['auteur_ou_collectif']+' · '+titre, sources=refs)

    codes = set()
    for rec in list(plan['cotes'].values()) + list(plan['noms'].values()) + [q for q in plan['lectures'] if q]:
        codes.update(rec['sources'].split())
    plan['sources'] = {k:q for k,q in plan['sources'].items() if k in codes}
    return plan
