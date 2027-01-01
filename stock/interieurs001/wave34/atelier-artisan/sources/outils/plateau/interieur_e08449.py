"""E08449 — Maison-atelier de présentation des petits bols de raisins ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E08449', 'entrance_id': '108449', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+11', 'plan_x': '555.230000000', 'plan_z': '3122.850000000', 'game_x': '3389.229980469', 'game_y': '0.219999999', 'game_z': '2904.850097656', 'angle_rad': '0.263195644', 'sx': '1.262777803', 'sy': '1.041831136', 'sz': '1.252586234', 'threshold_x': '3387.561463623', 'threshold_z': '2911.042489624', 'outward_x': '-0.260167472', 'outward_z': '0.965563507', 'shell_width': '21.012622636', 'shell_depth': '12.826483033', 'ground_storey_height': '3.893322954', 'upper_storey_height': '3.240094832', 'storeys': '3', 'door_width': '2.853877834', 'door_height': '2.856700974', 'door_local_x': '0.000000000', 'door_local_z': '6.413241516', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=230
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
