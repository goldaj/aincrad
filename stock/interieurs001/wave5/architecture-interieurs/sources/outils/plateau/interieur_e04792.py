"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e04792'
SCENE='E04792'
ROW={'origin': 'E04792', 'entrance_id': '104792', 'model': 'Cite4', 'sx': '0.737777773', 'sy': '1.090756893', 'sz': '0.916379331', 'shell_width': '12.276622141', 'shell_depth': '9.383724353', 'ground_storey_height': '4.176508144', 'upper_storey_height': '3.392253938', 'storeys': '2', 'door_width': '1.667377767', 'door_height': '2.990855401', 'door_local_x': '0.000000000', 'threshold_x': '3161.734987030', 'threshold_z': '2276.163215637', 'outward_x': '0.278152994', 'outward_z': '-0.960536783'}
PROFILE=['Cercle des petites sculptures de maisons', 'Sculptures de maisons', 'amis qui composent des miniatures décoratives', 'miniatures_grille', 'maquette', 'étagères', 'pierres', '695b47', 'bda685', '66818b', 'e9ddc7', '946c58', 'galerie']
INDEX=27
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
