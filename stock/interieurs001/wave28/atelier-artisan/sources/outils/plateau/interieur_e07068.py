"""E07068 — Maison-atelier de montage des porte-cartes de tablette ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E07068', 'entrance_id': '107068', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+10', 'plan_x': '-1698.050000000', 'plan_z': '2874.370000000', 'game_x': '1135.949951172', 'game_y': '0.524519980', 'game_z': '2656.370117188', 'angle_rad': '-2.442588284', 'sx': '1.023333361', 'sy': '1.010492444', 'sz': '1.187931029', 'threshold_x': '1139.863582764', 'threshold_z': '2651.714289856', 'outward_x': '0.643455868', 'outward_z': '-0.765483211', 'shell_width': '17.028267129', 'shell_depth': '12.164413735', 'ground_storey_height': '4.073295042', 'upper_storey_height': '3.142631501', 'storeys': '2', 'door_width': '2.312733396', 'door_height': '2.770770282', 'door_local_x': '0.000000000', 'door_local_z': '6.082206867', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=238
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
