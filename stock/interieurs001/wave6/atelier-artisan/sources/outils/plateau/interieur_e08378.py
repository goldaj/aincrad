"""E08378 — Patères et crochets de salle ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E08378', 'entrance_id': '108378', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+11', 'plan_x': '2515.370000000', 'plan_z': '3110.680000000', 'game_x': '5349.370117188', 'game_y': '0.239280000', 'game_z': '2892.679931641', 'angle_rad': '0.648215283', 'sx': '1.226666682', 'sy': '0.986378670', 'sz': '0.886206890', 'threshold_x': '5346.630607910', 'threshold_z': '2896.296960754', 'outward_x': '-0.603764659', 'outward_z': '0.797162616', 'shell_width': '20.411733584', 'shell_depth': '9.074758551', 'ground_storey_height': '3.776843926', 'upper_storey_height': '3.067637663', 'storeys': '2', 'door_width': '2.772266701', 'door_height': '2.704650312', 'door_local_x': '0.000000000', 'door_local_z': '4.537379276', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=256
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
