"""E06497 — Maison-atelier de décoration des petits pots à bourrelet au milieu ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E06497', 'entrance_id': '106497', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+09', 'plan_x': '1216.420000000', 'plan_z': '2777.730000000', 'game_x': '4050.419921875', 'game_y': '0.641079962', 'game_z': '2559.729980469', 'angle_rad': '3.064798168', 'sx': '0.802777805', 'sy': '1.034679413', 'sz': '1.022413784', 'threshold_x': '4050.018316269', 'threshold_z': '2554.510650024', 'outward_x': '-0.076719027', 'outward_z': '-0.997052752', 'shell_width': '13.358222682', 'shell_depth': '10.469517152', 'ground_storey_height': '4.170792713', 'upper_storey_height': '3.217852974', 'storeys': '2', 'door_width': '1.814277840', 'door_height': '2.837090950', 'door_local_x': '0.000000000', 'door_local_z': '5.234758576', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=183
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
