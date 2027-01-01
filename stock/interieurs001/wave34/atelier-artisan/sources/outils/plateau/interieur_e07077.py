"""E07077 — Maison-atelier de montage des supports de trois cartes en gradins ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E07077', 'entrance_id': '107077', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+10', 'plan_x': '-659.800000000', 'plan_z': '2876.280000000', 'game_x': '2174.199951172', 'game_y': '0.519999981', 'game_z': '2658.280029297', 'angle_rad': '-2.721491898', 'sx': '0.882777777', 'sy': '1.076557994', 'sz': '1.211206953', 'threshold_x': '2176.729198914', 'threshold_z': '2652.617872925', 'outward_x': '0.407852450', 'outward_z': '-0.913047852', 'shell_width': '14.689422205', 'shell_depth': '12.402759196', 'ground_storey_height': '4.122140559', 'upper_storey_height': '3.348095361', 'storeys': '2', 'door_width': '1.995077775', 'door_height': '2.951922019', 'door_local_x': '0.000000000', 'door_local_z': '6.201379598', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=247
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
