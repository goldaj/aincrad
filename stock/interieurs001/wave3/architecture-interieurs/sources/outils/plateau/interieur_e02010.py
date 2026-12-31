"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e02010'
SCENE='E02010'
ROW={'origin': 'E02010', 'entrance_id': '102010', 'model': 'Rue6', 'sx': '0.856666671', 'sy': '1.096155167', 'sz': '1.226724096', 'shell_width': '14.254933402', 'shell_depth': '12.561654742', 'ground_storey_height': '4.102908789', 'upper_storey_height': '3.409042568', 'storeys': '3', 'door_width': '1.847830009', 'door_height': '2.925638140', 'door_local_x': '0.000000000', 'threshold_x': '2069.799005737', 'threshold_z': '1761.634376221', 'outward_x': '-0.547855278', 'outward_z': '0.836573125'}
PROFILE=['Atelier des clochettes décoratives', 'Clochettes décoratives', 'artisan du cuivre pour décor de maison', 'clochettes_arche', 'cles', 'coffres', 'cachets', '4d4942', 'b18c60', '586d7b', 'e7dcca', '8c6b51', 'atelier']
INDEX=7
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
