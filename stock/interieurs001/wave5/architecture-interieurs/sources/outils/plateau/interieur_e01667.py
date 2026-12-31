"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e01667'
SCENE='E01667'
ROW={'origin': 'E01667', 'entrance_id': '101667', 'model': 'Cite6', 'sx': '1.009999946', 'sy': '0.975524545', 'sz': '1.233620667', 'shell_width': '16.806399109', 'shell_depth': '12.632275632', 'ground_storey_height': '3.932339440', 'upper_storey_height': '3.033881334', 'storeys': '2', 'door_width': '2.282599879', 'door_height': '2.674888302', 'door_local_x': '0.000000000', 'threshold_x': '2555.408666382', 'threshold_z': '1679.446145630', 'outward_x': '-0.128449433', 'outward_z': '-0.991716060'}
PROFILE=['Cercle des assemblages en bois', 'Assemblages de bois', "apprentis menuiserie et collection d'échantillons", 'bois_tenons', 'formes', 'rangement', 'gabarits', '685239', 'bca171', '7d7750', 'e8d5b6', '5a7568', 'atelier']
INDEX=6
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
