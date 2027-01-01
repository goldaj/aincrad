"""E06726 — Maison-atelier de montage des porte-cartes à tablette basse ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E06726', 'entrance_id': '106726', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+10', 'plan_x': '1857.210000000', 'plan_z': '2814.500000000', 'game_x': '4691.209960938', 'game_y': '0.603999972', 'game_z': '2596.500000000', 'angle_rad': '0.291295468', 'sx': '0.955555530', 'sy': '1.023733020', 'sz': '1.031896575', 'threshold_x': '4689.692629395', 'threshold_z': '2601.560738525', 'outward_x': '-0.287193359', 'outward_z': '0.957872630', 'shell_width': '15.900444021', 'shell_depth': '10.566620923', 'ground_storey_height': '4.126667803', 'upper_storey_height': '3.183809692', 'storeys': '2', 'door_width': '2.159555498', 'door_height': '2.807075940', 'door_local_x': '0.000000000', 'door_local_z': '5.283310462', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=187
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
