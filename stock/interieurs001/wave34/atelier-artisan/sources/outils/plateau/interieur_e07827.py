"""E07827 — Maison-atelier de préparation des pots à petites fleurs asymétriques ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E07827', 'entrance_id': '107827', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+10', 'plan_x': '1111.380000000', 'plan_z': '3010.360000000', 'game_x': '3945.379882812', 'game_y': '0.359999985', 'game_z': '2792.360107422', 'angle_rad': '-0.194604203', 'sx': '1.062777790', 'sy': '1.070420623', 'sz': '0.976724142', 'threshold_x': '3946.346933975', 'threshold_z': '2797.266540833', 'outward_x': '0.193378224', 'outward_z': '0.981124285', 'shell_width': '17.684622425', 'shell_depth': '10.001655216', 'ground_storey_height': '4.098640565', 'upper_storey_height': '3.329008137', 'storeys': '2', 'door_width': '2.401877805', 'door_height': '2.935093348', 'door_local_x': '0.000000000', 'door_local_z': '5.000827608', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=243
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
