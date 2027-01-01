"""E06707 — Maison-atelier de cahiers à double fermoir et dos arrondi ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E06707', 'entrance_id': '106707', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+10', 'plan_x': '-850.390000000', 'plan_z': '2811.260000000', 'game_x': '1983.609985352', 'game_y': '0.610000014', 'game_z': '2593.260009766', 'angle_rad': '0.380481761', 'sx': '0.866666685', 'sy': '0.985142648', 'sz': '1.109482710', 'threshold_x': '1981.500411224', 'threshold_z': '2598.534321289', 'outward_x': '-0.371367821', 'outward_z': '0.928485833', 'shell_width': '14.421333631', 'shell_depth': '11.361102947', 'ground_storey_height': '3.681478076', 'upper_storey_height': '3.063793636', 'storeys': '3', 'door_width': '1.958666707', 'door_height': '2.701261141', 'door_local_x': '0.000000000', 'door_local_z': '5.680551474', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=146
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
