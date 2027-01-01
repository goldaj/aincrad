"""E09816 — Maison-atelier de maquettes de passerelles à deux arches ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E09816', 'entrance_id': '109816', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+12', 'plan_x': '757.010000000', 'plan_z': '3324.890000000', 'game_x': '3591.010009766', 'game_y': '-0.029999999', 'game_z': '3106.889892578', 'angle_rad': '0.248709401', 'sx': '1.232222276', 'sy': '1.033833385', 'sz': '0.833620692', 'threshold_x': '3589.959393539', 'threshold_z': '3111.026703796', 'outward_x': '-0.246153276', 'outward_z': '0.969230914', 'shell_width': '20.504178680', 'shell_depth': '8.536275888', 'ground_storey_height': '3.958548029', 'upper_storey_height': '3.215221826', 'storeys': '2', 'door_width': '2.784822345', 'door_height': '2.834771140', 'door_local_x': '0.000000000', 'door_local_z': '4.268137944', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=338
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
