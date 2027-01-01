"""E09559 — Maison-atelier de porte-linges à tablette et deux barres obliques ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E09559', 'entrance_id': '109559', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+19_+11', 'plan_x': '2098.210000000', 'plan_z': '3285.070000000', 'game_x': '4932.209960938', 'game_y': '0.011720000', 'game_z': '3067.070068359', 'angle_rad': '-0.433888851', 'sx': '1.200555533', 'sy': '1.121295691', 'sz': '1.223275844', 'threshold_x': '4934.843014221', 'threshold_z': '3072.752880859', 'outward_x': '0.420402473', 'outward_z': '0.907337732', 'shell_width': '19.977244069', 'shell_depth': '12.526344639', 'ground_storey_height': '4.190281996', 'upper_storey_height': '3.487229598', 'storeys': '3', 'door_width': '2.713255505', 'door_height': '3.074592783', 'door_local_x': '0.000000000', 'door_local_z': '6.263172320', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=350
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
