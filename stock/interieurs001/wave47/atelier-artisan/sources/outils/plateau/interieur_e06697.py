"""E06697 — Maison-atelier de couture des pochettes à rabat en arc ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E06697', 'entrance_id': '106697', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+10', 'plan_x': '1490.060000000', 'plan_z': '2810.010000000', 'game_x': '4324.060058594', 'game_y': '0.610000014', 'game_z': '2592.010009766', 'angle_rad': '-0.282743342', 'sx': '0.818333334', 'sy': '1.133978009', 'sz': '1.114655156', 'threshold_x': '4325.652270508', 'threshold_z': '2597.490438843', 'outward_x': '0.278991109', 'outward_z': '0.960293685', 'shell_width': '13.617066673', 'shell_depth': '11.414068801', 'ground_storey_height': '4.072115031', 'upper_storey_height': '3.526671609', 'storeys': '3', 'door_width': '1.849433334', 'door_height': '3.109367701', 'door_local_x': '0.000000000', 'door_local_z': '5.707034401', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=103
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
