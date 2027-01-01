"""E09583 — Maison-atelier de montage des petites maquettes décoratives de portique ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E09583', 'entrance_id': '109583', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+11', 'plan_x': '-531.760000000', 'plan_z': '3289.730000000', 'game_x': '2302.239990234', 'game_y': '0.010000000', 'game_z': '3071.729980469', 'angle_rad': '-2.800380786', 'sx': '0.718333347', 'sy': '1.093562007', 'sz': '1.075000049', 'threshold_x': '2304.081790161', 'threshold_z': '3066.543286743', 'outward_x': '0.334629341', 'outward_z': '-0.942349831', 'shell_width': '11.953066891', 'shell_depth': '11.008000504', 'ground_storey_height': '4.187248925', 'upper_storey_height': '3.400977842', 'storeys': '2', 'door_width': '1.623433364', 'door_height': '2.998547023', 'door_local_x': '0.000000000', 'door_local_z': '5.504000252', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=363
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
