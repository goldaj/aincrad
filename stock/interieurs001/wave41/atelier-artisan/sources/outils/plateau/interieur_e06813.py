"""E06813 — Maison-atelier de préparation des plis à bande verticale ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E06813', 'entrance_id': '106813', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+10', 'plan_x': '-2156.680000000', 'plan_z': '2828.700000000', 'game_x': '677.320007324', 'game_y': '0.579999983', 'game_z': '2610.699951172', 'angle_rad': '0.002967060', 'sx': '1.234444449', 'sy': '1.083359003', 'sz': '0.825862049', 'threshold_x': '677.307461387', 'threshold_z': '2614.928346252', 'outward_x': '-0.002967055', 'outward_z': '0.999995598', 'shell_width': '20.541155632', 'shell_depth': '8.456827386', 'ground_storey_height': '3.890342180', 'upper_storey_height': '3.369246500', 'storeys': '3', 'door_width': '2.789844455', 'door_height': '2.970570386', 'door_local_x': '0.000000000', 'door_local_z': '4.228413693', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=166
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
