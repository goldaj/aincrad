"""E06652 — Maison-atelier de bourses à frange de trois petits nœuds ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E06652', 'entrance_id': '106652', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+10', 'plan_x': '2296.770000000', 'plan_z': '2803.510000000', 'game_x': '5130.770019531', 'game_y': '0.617960036', 'game_z': '2585.510009766', 'angle_rad': '-2.910511041', 'sx': '1.266666614', 'sy': '0.986114442', 'sz': '0.916379293', 'threshold_x': '5131.844599075', 'threshold_z': '2580.942861023', 'outward_x': '0.229030520', 'outward_z': '-0.973419242', 'shell_width': '21.077332464', 'shell_depth': '9.383723959', 'ground_storey_height': '3.541136962', 'upper_storey_height': '3.066815916', 'storeys': '3', 'door_width': '2.862666549', 'door_height': '2.703925801', 'door_local_x': '0.000000000', 'door_local_z': '4.691861979', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=155
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
