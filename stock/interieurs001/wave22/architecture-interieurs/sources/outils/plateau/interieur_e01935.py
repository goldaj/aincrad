"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17_1 import construire as build,lancer
CLE='e01935'
SCENE='E01935'
ROW={'origin': 'E01935', 'entrance_id': '101935', 'model': 'Cite5', 'sx': '1.061666663', 'sy': '1.115258336', 'sz': '0.930172408', 'shell_width': '17.666133268', 'shell_depth': '9.524965455', 'ground_storey_height': '4.167720402', 'upper_storey_height': '3.468453425', 'storeys': '3', 'door_width': '2.399366658', 'door_height': '3.058038357', 'door_local_x': '0.000000000', 'threshold_x': '1693.967064819', 'threshold_z': '1746.035252075', 'outward_x': '0.488621232', 'outward_z': '0.872496012'}
PROFILE=['Salle des plantes dessinées', 'Salle des plantes dessinées', 'habitants classent feuilles et plans de jardin', 'plantes_dessinees', 'herbier', 'effets', 'graphique', '574b41', '988776', '65766c', 'e5dcc9', '463b33', 'pairedplinth:herbariumopen:routeboard']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
