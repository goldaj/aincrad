"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e00591'
SCENE='E00591'
ROW={'origin': 'E00591', 'entrance_id': '100591', 'model': 'Rue6', 'sx': '0.852777760', 'sy': '1.145046473', 'sz': '1.168103447', 'shell_width': '14.190221924', 'shell_depth': '11.961379295', 'ground_storey_height': '4.285908947', 'upper_storey_height': '3.561094530', 'storeys': '3', 'door_width': '1.839441628', 'door_height': '3.056129035', 'door_local_x': '0.000000000', 'threshold_x': '3667.495499229', 'threshold_z': '1414.245120850', 'outward_x': '0.092891933', 'outward_z': '-0.995676197'}
PROFILE=['Cabinet des clefs et ferrures', 'Clefs et ferrures', 'artisan de ferrures en cuivre et collectionneurs', 'vitrine', 'cles', 'etagere', 'etuis', '4d4d47', '988b72', '786b52', 'e5dec7', '525b69', 'galerie']
INDEX=17
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
