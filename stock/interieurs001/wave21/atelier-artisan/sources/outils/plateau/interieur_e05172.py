"""E05172 — Maison-atelier du réparateur de tabourets de cuisine ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E05172', 'entrance_id': '105172', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+09', 'plan_x': '1183.470000000', 'plan_z': '2562.200000000', 'game_x': '4017.469970703', 'game_y': '0.919999957', 'game_z': '2344.199951172', 'angle_rad': '3.040189023', 'sx': '0.765000014', 'sy': '1.080873847', 'sz': '0.932758600', 'threshold_x': '4016.986524467', 'threshold_z': '2339.448759766', 'outward_x': '-0.101229936', 'outward_z': '-0.994863056', 'shell_width': '12.729600229', 'shell_depth': '9.551448066', 'ground_storey_height': '4.138665960', 'upper_storey_height': '3.361517664', 'storeys': '2', 'door_width': '1.728900031', 'door_height': '2.963756088', 'door_local_x': '0.000000000', 'door_local_z': '4.775724033', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=31
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
