"""E07616 — Maison-atelier de porte-registres à deux jambes et traverse ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E07616', 'entrance_id': '107616', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+10', 'plan_x': '-2000.200000000', 'plan_z': '2970.360000000', 'game_x': '833.799987793', 'game_y': '0.409999996', 'game_z': '2752.360107422', 'angle_rad': '-0.018151425', 'sx': '0.745555552', 'sy': '0.994520485', 'sz': '1.211206882', 'threshold_x': '833.912545481', 'threshold_z': '2758.560465088', 'outward_x': '0.018150428', 'outward_z': '0.999835267', 'shell_width': '12.406044382', 'shell_depth': '12.402758471', 'ground_storey_height': '3.716523054', 'upper_storey_height': '3.092958710', 'storeys': '3', 'door_width': '1.684955547', 'door_height': '2.726975171', 'door_local_x': '0.000000000', 'door_local_z': '6.201379235', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=204
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
