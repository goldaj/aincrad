"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e02866'
SCENE='E02866'
ROW={'origin': 'E02866', 'entrance_id': '102866', 'model': 'Cite11', 'sx': '1.252222231', 'sy': '1.208752513', 'sz': '1.089655139', 'shell_width': '20.836977926', 'shell_depth': '11.158068621', 'ground_storey_height': '4.340630274', 'upper_storey_height': '3.759220315', 'storeys': '3', 'door_width': '2.830022242', 'door_height': '3.314399390', 'door_local_x': '0.000000000', 'threshold_x': '3036.570512390', 'threshold_z': '1920.458334961', 'outward_x': '0.086112480', 'outward_z': '0.996285421'}
PROFILE=['Logis des médiateurs de quartier', 'Médiateurs', 'groupe de voisins qui se réunissent', 'rond', 'registre', 'banquettes', 'tasses', '645045', 'ab855e', '77846e', 'e1d6b7', '715047', 'salon']
INDEX=16
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
