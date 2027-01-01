"""E09504 — Maison-atelier de assemblage des petits motifs de soleil ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E09504', 'entrance_id': '109504', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+00_+11', 'plan_x': '-2633.880000000', 'plan_z': '3279.520000000', 'game_x': '200.119995117', 'game_y': '0.020000000', 'game_z': '3061.520019531', 'angle_rad': '-2.532472736', 'sx': '1.018888914', 'sy': '1.139798403', 'sz': '1.086206868', 'threshold_x': '203.301915283', 'threshold_z': '3056.958843994', 'outward_x': '0.572145881', 'outward_z': '-0.820151871', 'shell_width': '16.954311535', 'shell_depth': '11.122758331', 'ground_storey_height': '4.093016064', 'upper_storey_height': '3.544773033', 'storeys': '3', 'door_width': '2.302688946', 'door_height': '3.125327220', 'door_local_x': '0.000000000', 'door_local_z': '5.561379166', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=370
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
