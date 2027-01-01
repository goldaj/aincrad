"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02530'
SCENE='E02530'
ROW={'origin': 'E02530', 'entrance_id': '102530', 'model': 'Cite5', 'sx': '1.407222254', 'sy': '1.062934875', 'sz': '1.062931032', 'shell_width': '23.416178304', 'shell_depth': '10.884413770', 'ground_storey_height': '3.972187630', 'upper_storey_height': '3.305727463', 'storeys': '3', 'door_width': '3.180322294', 'door_height': '2.914567429', 'door_local_x': '0.000000000', 'threshold_x': '2322.905095520', 'threshold_z': '1846.958582153', 'outward_x': '0.509942498', 'outward_z': '-0.860208491'}
PROFILE=['Maison des collecteurs de feuilles de tilleul', 'Maison des collecteurs de feuilles de tilleul', 'occupants partagent herbier et graphique', 'maison_des_collecteurs_de_feuilles_de_tilleul', 'herbier', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'chestdesk:herbariumopen:slate']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
