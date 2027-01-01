"""E09773 — Maison-atelier de montage des petits cadres à deux pendants ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E09773', 'entrance_id': '109773', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+12', 'plan_x': '1921.430000000', 'plan_z': '3318.700000000', 'game_x': '4755.430175781', 'game_y': '-0.020000000', 'game_z': '3100.699951172', 'angle_rad': '0.390604691', 'sx': '1.246666652', 'sy': '0.943773150', 'sz': '1.164655188', 'threshold_x': '4753.159764557', 'threshold_z': '3106.213843994', 'outward_x': '-0.380747630', 'outward_z': '0.924678994', 'shell_width': '20.744533097', 'shell_depth': '11.926069123', 'ground_storey_height': '3.389089383', 'upper_storey_height': '2.935134498', 'storeys': '3', 'door_width': '2.817466635', 'door_height': '2.587825979', 'door_local_x': '0.000000000', 'door_local_z': '5.963034562', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=359
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
