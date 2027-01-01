"""E06705 — Maison-atelier de préparation des pelotes de laine avec panier ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E06705', 'entrance_id': '106705', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+10', 'plan_x': '-1586.720000000', 'plan_z': '2811.060000000', 'game_x': '1247.280029297', 'game_y': '0.610000014', 'game_z': '2593.060058594', 'angle_rad': '0.399854939', 'sx': '1.182222210', 'sy': '1.129091859', 'sz': '1.148275841', 'threshold_x': '1244.991357269', 'threshold_z': '2598.475466919', 'outward_x': '-0.389284729', 'outward_z': '0.921117474', 'shell_width': '19.672177573', 'shell_depth': '11.758344608', 'ground_storey_height': '4.054568865', 'upper_storey_height': '3.511475681', 'storeys': '3', 'door_width': '2.671822194', 'door_height': '3.095969877', 'door_local_x': '0.000000000', 'door_local_z': '5.879172304', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=133
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
