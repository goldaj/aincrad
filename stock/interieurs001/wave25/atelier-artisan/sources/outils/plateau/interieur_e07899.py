"""E07899 — Maison-atelier de préparation des cartes de voeux pliées ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E07899', 'entrance_id': '107899', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+10', 'plan_x': '958.440000000', 'plan_z': '3024.030000000', 'game_x': '3792.439941406', 'game_y': '0.340000004', 'game_z': '2806.030029297', 'angle_rad': '-0.188670087', 'sx': '1.050000044', 'sy': '1.002092361', 'sz': '1.002586216', 'threshold_x': '3793.402694931', 'threshold_z': '2811.072178955', 'outward_x': '0.187552748', 'outward_z': '0.982254533', 'shell_width': '17.472000724', 'shell_depth': '10.266482850', 'ground_storey_height': '3.598513670', 'upper_storey_height': '3.116507244', 'storeys': '3', 'door_width': '2.373000098', 'door_height': '2.747737255', 'door_local_x': '0.000000000', 'door_local_z': '5.133241425', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=185
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
