"""E08938 — Maison-atelier de fabrication des étuis de voyage ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E08938', 'entrance_id': '108938', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+11', 'plan_x': '-1927.650000000', 'plan_z': '3199.520000000', 'game_x': '906.349975586', 'game_y': '0.119999997', 'game_z': '2981.520019531', 'angle_rad': '2.670004677', 'sx': '0.985555539', 'sy': '0.990480363', 'sz': '1.006034462', 'threshold_x': '904.009915619', 'threshold_z': '2976.931353760', 'outward_x': '-0.454301503', 'outward_z': '-0.890847992', 'shell_width': '16.399644169', 'shell_depth': '10.301792895', 'ground_storey_height': '3.992626345', 'upper_storey_height': '3.080393930', 'storeys': '2', 'door_width': '2.227355518', 'door_height': '2.715897156', 'door_local_x': '0.000000000', 'door_local_z': '5.150896447', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=256
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
