"""E09880 — Maison-atelier de fabrication des petites maquettes de kiosque à deux arches ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E09880', 'entrance_id': '109880', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+19_+12', 'plan_x': '2160.500000000', 'plan_z': '3336.120000000', 'game_x': '4994.500000000', 'game_y': '-0.049999997', 'game_z': '3118.120117188', 'angle_rad': '-0.466526522', 'sx': '0.887777770', 'sy': '1.060453534', 'sz': '1.195689706', 'threshold_x': '4997.253563232', 'threshold_z': '3123.587834473', 'outward_x': '0.449786717', 'outward_z': '0.893135997', 'shell_width': '14.772622100', 'shell_depth': '12.243862591', 'ground_storey_height': '4.060476582', 'upper_storey_height': '3.298010491', 'storeys': '2', 'door_width': '2.006377761', 'door_height': '2.907763591', 'door_local_x': '0.000000000', 'door_local_z': '6.121931295', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=402
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
