"""E06855 — Maison-atelier de montage des cahiers à couverture rigide ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E06855', 'entrance_id': '106855', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+10', 'plan_x': '-1802.240000000', 'plan_z': '2836.370000000', 'game_x': '1031.760009766', 'game_y': '0.569999993', 'game_z': '2618.370117188', 'angle_rad': '0.597077149', 'sx': '1.240555523', 'sy': '0.980968714', 'sz': '1.160344834', 'threshold_x': '1028.419834290', 'threshold_z': '2623.283191528', 'outward_x': '-0.562227732', 'outward_z': '0.826982453', 'shell_width': '20.642843901', 'shell_depth': '11.881931104', 'ground_storey_height': '3.522658651', 'upper_storey_height': '3.050812700', 'storeys': '3', 'door_width': '2.803655482', 'door_height': '2.689816213', 'door_local_x': '0.000000000', 'door_local_z': '5.940965552', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=208
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
