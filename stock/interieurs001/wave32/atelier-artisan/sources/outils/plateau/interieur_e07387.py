"""E07387 — Maison-atelier de fabrication des petites jardinières à trois rangées ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E07387', 'entrance_id': '107387', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+10', 'plan_x': '-1242.060000000', 'plan_z': '2930.800000000', 'game_x': '1591.939941406', 'game_y': '0.459999979', 'game_z': '2712.800048828', 'angle_rad': '2.793923058', 'sx': '1.296111092', 'sy': '1.073888302', 'sz': '1.256034443', 'threshold_x': '1589.748885040', 'threshold_z': '2706.753917847', 'outward_x': '-0.340707760', 'outward_z': '-0.940169252', 'shell_width': '21.567288563', 'shell_depth': '12.861792697', 'ground_storey_height': '4.013120584', 'upper_storey_height': '3.339792619', 'storeys': '3', 'door_width': '2.929211067', 'door_height': '2.944601724', 'door_local_x': '0.000000000', 'door_local_z': '6.430896348', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=202
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
