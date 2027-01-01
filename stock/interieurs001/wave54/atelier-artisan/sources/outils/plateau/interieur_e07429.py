"""E07429 — Maison-atelier de treillis à losanges et traverse médiane ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E07429', 'entrance_id': '107429', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+10', 'plan_x': '-2136.570000000', 'plan_z': '2936.180000000', 'game_x': '697.429992676', 'game_y': '0.449999988', 'game_z': '2718.179931641', 'angle_rad': '-0.054803337', 'sx': '0.826666662', 'sy': '1.076745987', 'sz': '1.196551731', 'threshold_x': '697.765568771', 'threshold_z': '2724.297078857', 'outward_x': '0.054775909', 'outward_z': '0.998498673', 'shell_width': '13.755733261', 'shell_depth': '12.252689727', 'ground_storey_height': '3.866594839', 'upper_storey_height': '3.348680019', 'storeys': '3', 'door_width': '1.868266657', 'door_height': '2.952437496', 'door_local_x': '0.000000000', 'door_local_z': '6.126344864', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=244
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
