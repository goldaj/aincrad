"""E05047 — Maison-atelier de montage de petits escabeaux à deux marches ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E05047', 'entrance_id': '105047', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+09', 'plan_x': '-1873.860000000', 'plan_z': '2541.480000000', 'game_x': '960.140014648', 'game_y': '0.939999998', 'game_z': '2323.479980469', 'angle_rad': '2.887472714', 'sx': '0.765000007', 'sy': '1.085635781', 'sz': '1.161206859', 'threshold_x': '958.645383759', 'threshold_z': '2317.725537720', 'outward_x': '-0.251393709', 'outward_z': '-0.967884912', 'shell_width': '12.729600115', 'shell_depth': '11.890758235', 'ground_storey_height': '4.156899407', 'upper_storey_height': '3.376327280', 'storeys': '2', 'door_width': '1.728900016', 'door_height': '2.976813312', 'door_local_x': '0.000000000', 'door_local_z': '5.945379117', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=3
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
