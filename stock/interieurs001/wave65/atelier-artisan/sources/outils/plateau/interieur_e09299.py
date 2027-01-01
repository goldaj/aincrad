"""E09299 — Maison-atelier de maquettes de petits porches à trois traverses hautes ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E09299', 'entrance_id': '109299', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+11', 'plan_x': '2324.260000000', 'plan_z': '3251.110000000', 'game_x': '5158.259765625', 'game_y': '0.059999999', 'game_z': '3033.110107422', 'angle_rad': '2.660230852', 'sx': '1.018888888', 'sy': '1.057241678', 'sz': '1.033620695', 'threshold_x': '5155.809576416', 'threshold_z': '3028.419340210', 'outward_x': '-0.462986658', 'outward_z': '-0.886365249', 'shell_width': '16.954311092', 'shell_depth': '10.584275922', 'ground_storey_height': '3.950912152', 'upper_storey_height': '3.288021619', 'storeys': '3', 'door_width': '2.302688886', 'door_height': '2.898956682', 'door_local_x': '0.000000000', 'door_local_z': '5.292137961', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=359
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
