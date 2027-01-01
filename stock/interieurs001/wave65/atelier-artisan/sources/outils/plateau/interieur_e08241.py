"""E08241 — Maison-atelier de pains ovales à deux entailles longues ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E08241', 'entrance_id': '108241', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+11', 'plan_x': '-2387.990000000', 'plan_z': '3086.360000000', 'game_x': '446.010009766', 'game_y': '0.259999990', 'game_z': '2868.360107422', 'angle_rad': '0.326027516', 'sx': '1.316666610', 'sy': '1.089348078', 'sz': '0.876724132', 'threshold_x': '444.572317657', 'threshold_z': '2872.612473145', 'outward_x': '-0.320282343', 'outward_z': '0.947322131', 'shell_width': '21.909332398', 'shell_depth': '8.977655114', 'ground_storey_height': '3.911848947', 'upper_storey_height': '3.387872522', 'storeys': '3', 'door_width': '2.975666540', 'door_height': '2.986992429', 'door_local_x': '0.000000000', 'door_local_z': '4.488827557', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=291
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
