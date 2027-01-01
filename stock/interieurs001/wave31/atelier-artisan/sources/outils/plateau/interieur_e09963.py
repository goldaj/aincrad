"""E09963 — Maison-atelier de montage des plateaux de repas à deux niches ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E09963', 'entrance_id': '109963', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+12', 'plan_x': '-2416.360000000', 'plan_z': '3348.690000000', 'game_x': '417.640014648', 'game_y': '-0.059999999', 'game_z': '3130.689941406', 'angle_rad': '0.386241368', 'sx': '0.885555584', 'sy': '1.010377526', 'sz': '1.197413805', 'threshold_x': '415.330500641', 'threshold_z': '3136.369056396', 'outward_x': '-0.376709345', 'outward_z': '0.926331512', 'shell_width': '14.735644925', 'shell_depth': '12.261517365', 'ground_storey_height': '3.868735548', 'upper_storey_height': '3.142274107', 'storeys': '2', 'door_width': '2.001355621', 'door_height': '2.770455177', 'door_local_x': '0.000000000', 'door_local_z': '6.130758683', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=388
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
