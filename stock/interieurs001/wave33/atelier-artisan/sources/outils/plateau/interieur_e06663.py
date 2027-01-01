"""E06663 — Maison-atelier de couture des petits coussins à trois galbes ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E06663', 'entrance_id': '106663', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+10', 'plan_x': '2382.270000000', 'plan_z': '2804.400000000', 'game_x': '5216.270019531', 'game_y': '0.614400029', 'game_z': '2586.399902344', 'angle_rad': '0.200538322', 'sx': '1.385000005', 'sy': '1.091656327', 'sz': '1.113793134', 'threshold_x': '5215.134075165', 'threshold_z': '2591.988239746', 'outward_x': '-0.199196893', 'outward_z': '0.979959488', 'shell_width': '23.046400083', 'shell_depth': '11.405241694', 'ground_storey_height': '4.179952077', 'upper_storey_height': '3.395051178', 'storeys': '2', 'door_width': '3.130100011', 'door_height': '2.993321649', 'door_local_x': '0.000000000', 'door_local_z': '5.702620847', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=166
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
