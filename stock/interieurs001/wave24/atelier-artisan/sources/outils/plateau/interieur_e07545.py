"""E07545 — Maison-atelier de préparation des billets en liasses ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E07545', 'entrance_id': '107545', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+10', 'plan_x': '1210.920000000', 'plan_z': '2956.260000000', 'game_x': '4044.919921875', 'game_y': '0.419999987', 'game_z': '2738.260009766', 'angle_rad': '2.982593160', 'sx': '0.967777766', 'sy': '1.065235734', 'sz': '0.973275849', 'threshold_x': '4044.130934219', 'threshold_z': '2733.339694214', 'outward_x': '-0.158330400', 'outward_z': '-0.987386188', 'shell_width': '16.103822033', 'shell_depth': '9.966344696', 'ground_storey_height': '4.078787625', 'upper_storey_height': '3.312883133', 'storeys': '2', 'door_width': '2.187177752', 'door_height': '2.920876383', 'door_local_x': '0.000000000', 'door_local_z': '4.983172348', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=219
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
