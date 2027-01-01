"""E09619 — Maison-atelier de plateaux de collation à coupe et serviette roulée ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E09619', 'entrance_id': '109619', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+12', 'plan_x': '1871.800000000', 'plan_z': '3295.600000000', 'game_x': '4705.799804688', 'game_y': '0.000000000', 'game_z': '3077.600097656', 'angle_rad': '-2.639985043', 'sx': '1.265555542', 'sy': '1.079859495', 'sz': '1.249137955', 'threshold_x': '4708.875031128', 'threshold_z': '3071.992379150', 'outward_x': '0.480835730', 'outward_z': '-0.876810698', 'shell_width': '21.058844214', 'shell_depth': '12.791172659', 'ground_storey_height': '4.035434933', 'upper_storey_height': '3.358363030', 'storeys': '3', 'door_width': '2.860155524', 'door_height': '2.960974736', 'door_local_x': '0.000000000', 'door_local_z': '6.395586330', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=324
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
