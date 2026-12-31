"""E08490 — Boîtes à thé étamées ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E08490', 'entrance_id': '108490', 'model': 'Rue6', 'bank': 'ville', 'role_hint': 'Cuivre', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+11', 'plan_x': '899.370000000', 'plan_z': '3129.020000000', 'game_x': '3733.370117188', 'game_y': '0.209999993', 'game_z': '2911.020019531', 'angle_rad': '-0.151145528', 'sx': '1.045555501', 'sy': '1.079639792', 'sz': '1.242241332', 'threshold_x': '3734.327788315', 'threshold_z': '2917.307783203', 'outward_x': '0.150570699', 'outward_z': '0.988599244', 'shell_width': '17.398043544', 'shell_depth': '12.720551243', 'ground_storey_height': '4.041091743', 'upper_storey_height': '3.357679754', 'storeys': '3', 'door_width': '2.255263217', 'door_height': '2.881558606', 'door_local_x': '0.000000000', 'door_local_z': '6.360275622', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=304
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
