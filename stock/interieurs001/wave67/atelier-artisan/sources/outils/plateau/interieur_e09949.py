"""E09949 — Maison-atelier de maquettes de passerelles à deux rampes ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E09949', 'entrance_id': '109949', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+01_+12', 'plan_x': '-2486.760000000', 'plan_z': '3346.850000000', 'game_x': '347.239990234', 'game_y': '-0.059999999', 'game_z': '3128.850097656', 'angle_rad': '0.398807736', 'sx': '1.427777749', 'sy': '1.096517444', 'sz': '0.963793120', 'threshold_x': '345.323778687', 'threshold_z': '3133.397472229', 'outward_x': '-0.388319918', 'outward_z': '0.921524629', 'shell_width': '23.758221738', 'shell_depth': '9.869241552', 'ground_storey_height': '3.937594140', 'upper_storey_height': '3.410169250', 'storeys': '3', 'door_width': '3.226777712', 'door_height': '3.006650831', 'door_local_x': '0.000000000', 'door_local_z': '4.934620776', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=374
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
