"""E06995 — Atelier des franges nouées ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E06995', 'entrance_id': '106995', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+10', 'plan_x': '823.950000000', 'plan_z': '2861.900000000', 'game_x': '3657.949951172', 'game_y': '0.544399977', 'game_z': '2643.899902344', 'angle_rad': '-0.455879987', 'sx': '1.256111084', 'sy': '1.062980413', 'sz': '0.832758597', 'threshold_x': '3659.827066803', 'threshold_z': '2647.728189087', 'outward_x': '0.440252601', 'outward_z': '0.897873959', 'shell_width': '20.901688437', 'shell_depth': '8.527448031', 'ground_storey_height': '4.070152003', 'upper_storey_height': '3.305869086', 'storeys': '2', 'door_width': '2.838811050', 'door_height': '2.914692294', 'door_local_x': '0.000000000', 'door_local_z': '4.263724016', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=110
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
