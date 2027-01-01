"""E08686 — Maison-atelier de présentation des petits plats à trois morceaux cuits ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E08686', 'entrance_id': '108686', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+20_+11', 'plan_x': '2300.990000000', 'plan_z': '3160.290000000', 'game_x': '5134.990234375', 'game_y': '0.170000002', 'game_z': '2942.290039062', 'angle_rad': '2.653947639', 'sx': '1.089999988', 'sy': '1.035478711', 'sz': '1.097413799', 'threshold_x': '5132.357583618', 'threshold_z': '2937.326210022', 'outward_x': '-0.468546704', 'outward_z': '-0.883438728', 'shell_width': '18.137599803', 'shell_depth': '11.237517297', 'ground_storey_height': '4.174014685', 'upper_storey_height': '3.220338792', 'storeys': '2', 'door_width': '2.463399973', 'door_height': '2.839282626', 'door_local_x': '0.000000000', 'door_local_z': '5.618758649', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=273
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
