"""E07851 — Atelier des dossiers à ruban ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E07851', 'entrance_id': '107851', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+10', 'plan_x': '1217.700000000', 'plan_z': '3015.150000000', 'game_x': '4051.699951172', 'game_y': '0.351399988', 'game_z': '2797.149902344', 'angle_rad': '3.020466803', 'sx': '1.231666681', 'sy': '1.068101764', 'sz': '0.962931049', 'threshold_x': '4051.104234848', 'threshold_z': '2792.255817871', 'outward_x': '-0.120829885', 'outward_z': '-0.992673229', 'shell_width': '20.494933574', 'shell_depth': '9.860413939', 'ground_storey_height': '3.991496291', 'upper_storey_height': '3.321796485', 'storeys': '3', 'door_width': '2.783566699', 'door_height': '2.928735036', 'door_local_x': '0.000000000', 'door_local_z': '4.930206970', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=234
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
