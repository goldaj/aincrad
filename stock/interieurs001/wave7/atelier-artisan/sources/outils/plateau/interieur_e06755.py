"""E06755 — Coupes de pousses d’herbes ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E06755', 'entrance_id': '106755', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+20_+10', 'plan_x': '2440.320000000', 'plan_z': '2819.560000000', 'game_x': '5274.319824219', 'game_y': '0.599999964', 'game_z': '2601.560058594', 'angle_rad': '-2.948733773', 'sx': '0.859444472', 'sy': '0.932487428', 'sz': '1.105172390', 'threshold_x': '5275.404360428', 'threshold_z': '2596.006482544', 'outward_x': '0.191665553', 'outward_z': '-0.981460298', 'shell_width': '14.301156021', 'shell_depth': '11.316965270', 'ground_storey_height': '3.570494363', 'upper_storey_height': '2.900035902', 'storeys': '2', 'door_width': '1.942344508', 'door_height': '2.556880528', 'door_local_x': '0.000000000', 'door_local_z': '5.658482635', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=150
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
