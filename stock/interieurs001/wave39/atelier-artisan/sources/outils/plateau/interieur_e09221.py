"""E09221 — Maison-atelier de sculpture de petits poissons à queue fourchue ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E09221', 'entrance_id': '109221', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+11', 'plan_x': '-2546.010000000', 'plan_z': '3238.570000000', 'game_x': '287.989990234', 'game_y': '0.070000000', 'game_z': '3020.570068359', 'angle_rad': '0.578402138', 'sx': '1.306111091', 'sy': '1.025403500', 'sz': '1.138793117', 'threshold_x': '284.802467651', 'threshold_z': '3025.452264404', 'outward_x': '-0.546686686', 'outward_z': '0.837337248', 'shell_width': '21.733688558', 'shell_depth': '11.661241519', 'ground_storey_height': '3.926270000', 'upper_storey_height': '3.189004884', 'storeys': '2', 'door_width': '2.951811066', 'door_height': '2.811656396', 'door_local_x': '0.000000000', 'door_local_z': '5.830620759', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=270
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
