"""E08029 — Maison-atelier de petits treillis à trois barres croisées ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E08029', 'entrance_id': '108029', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+11', 'plan_x': '-954.650000000', 'plan_z': '3047.890000000', 'game_x': '1879.349975586', 'game_y': '0.310000002', 'game_z': '2829.889892578', 'angle_rad': '-0.121823985', 'sx': '0.772222206', 'sy': '1.001196384', 'sz': '1.143965548', 'threshold_x': '1880.061747589', 'threshold_z': '2835.703587036', 'outward_x': '0.121522875', 'outward_z': '0.992588631', 'shell_width': '12.849777516', 'shell_depth': '11.714207209', 'ground_storey_height': '3.741470889', 'upper_storey_height': '3.113720756', 'storeys': '3', 'door_width': '1.745222187', 'door_height': '2.745280486', 'door_local_x': '0.000000000', 'door_local_z': '5.857103605', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=262
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
