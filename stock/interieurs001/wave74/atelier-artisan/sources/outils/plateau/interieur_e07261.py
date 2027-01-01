"""E07261 — Maison-atelier de bobines à fil rond et deux boutons obliques ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E07261', 'entrance_id': '107261', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+10', 'plan_x': '622.440000000', 'plan_z': '2909.550000000', 'game_x': '3456.439941406', 'game_y': '0.479999989', 'game_z': '2691.550048828', 'angle_rad': '2.932851265', 'sx': '0.869444433', 'sy': '1.098668456', 'sz': '1.139655139', 'threshold_x': '3455.230754395', 'threshold_z': '2685.841678467', 'outward_x': '-0.207228774', 'outward_z': '-0.978292510', 'shell_width': '14.467555365', 'shell_depth': '11.670068622', 'ground_storey_height': '3.945318426', 'upper_storey_height': '3.416858898', 'storeys': '3', 'door_width': '1.964944419', 'door_height': '3.012548907', 'door_local_x': '0.000000000', 'door_local_z': '5.835034311', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=204
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
