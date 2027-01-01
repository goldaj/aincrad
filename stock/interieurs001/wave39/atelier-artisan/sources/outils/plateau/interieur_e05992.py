"""E05992 — Maison-atelier de montage de petites boîtes à séparation transversale ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E05992', 'entrance_id': '105992', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+09', 'plan_x': '-933.830000000', 'plan_z': '2693.140000000', 'game_x': '1900.170043945', 'game_y': '0.750000000', 'game_z': '2475.139892578', 'angle_rad': '2.415535691', 'sx': '1.392222187', 'sy': '1.095107913', 'sz': '1.066379331', 'threshold_x': '1896.545098267', 'threshold_z': '2471.057018127', 'outward_x': '-0.663926208', 'outward_z': '-0.747798094', 'shell_width': '23.166577186', 'shell_depth': '10.919724347', 'ground_storey_height': '4.092418271', 'upper_storey_height': '3.405785609', 'storeys': '3', 'door_width': '3.146422142', 'door_height': '3.002785897', 'door_local_x': '0.000000000', 'door_local_z': '5.459862174', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=97
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
