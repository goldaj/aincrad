"""E05923 — Maison-atelier de montage de petits chandeliers à branche oblique ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E05923', 'entrance_id': '105923', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+09', 'plan_x': '-1856.690000000', 'plan_z': '2682.720000000', 'game_x': '977.309997559', 'game_y': '0.769999981', 'game_z': '2464.719970703', 'angle_rad': '-2.449046019', 'sx': '1.363333386', 'sy': '0.999062181', 'sz': '1.144827585', 'threshold_x': '981.052571716', 'threshold_z': '2460.208815308', 'outward_x': '0.638499197', 'outward_z': '-0.769622489', 'shell_width': '22.685867542', 'shell_depth': '11.723034475', 'ground_storey_height': '4.027219650', 'upper_storey_height': '3.107083381', 'storeys': '2', 'door_width': '3.081133452', 'door_height': '2.739428499', 'door_local_x': '0.000000000', 'door_local_z': '5.861517238', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=39
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
