"""E09415 — Maison-atelier de montage des petits mobiles à potence ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E09415', 'entrance_id': '109415', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+11', 'plan_x': '-2279.830000000', 'plan_z': '3266.690000000', 'game_x': '554.169982910', 'game_y': '0.039999999', 'game_z': '3048.689941406', 'angle_rad': '-2.745228370', 'sx': '1.261666656', 'sy': '0.986179709', 'sz': '0.912931066', 'threshold_x': '555.974540253', 'threshold_z': '3044.378122253', 'outward_x': '0.386067059', 'outward_z': '-0.922470718', 'shell_width': '20.994133149', 'shell_depth': '9.348414113', 'ground_storey_height': '3.975290409', 'upper_storey_height': '3.067018896', 'storeys': '2', 'door_width': '2.851366642', 'door_height': '2.704104763', 'door_local_x': '0.000000000', 'door_local_z': '4.674207057', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=292
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
