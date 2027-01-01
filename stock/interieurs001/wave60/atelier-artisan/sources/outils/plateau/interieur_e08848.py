"""E08848 — Maison-atelier de pochettes à rabat en W ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E08848', 'entrance_id': '108848', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+11', 'plan_x': '1852.640000000', 'plan_z': '3184.750000000', 'game_x': '4686.640136719', 'game_y': '0.142999992', 'game_z': '2966.750000000', 'angle_rad': '0.481710865', 'sx': '0.884444472', 'sy': '1.003014803', 'sz': '1.116379325', 'threshold_x': '4683.992000427', 'threshold_z': '2971.815417480', 'outward_x': '-0.463296028', 'outward_z': '0.886203583', 'shell_width': '14.717156016', 'shell_depth': '11.431724292', 'ground_storey_height': '3.601826157', 'upper_storey_height': '3.119376037', 'storeys': '3', 'door_width': '1.998844507', 'door_height': '2.750266590', 'door_local_x': '0.000000000', 'door_local_z': '5.715862146', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=263
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
