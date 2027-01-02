"""E05374 — Maison-atelier de suspensions ornementales à losange et anneau inférieur ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E05374', 'entrance_id': '105374', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+09', 'plan_x': '-825.490000000', 'plan_z': '2592.770000000', 'game_x': '2008.510009766', 'game_y': '0.879999995', 'game_z': '2374.770019531', 'angle_rad': '-2.729171359', 'sx': '1.233333353', 'sy': '1.048913956', 'sz': '1.207758644', 'threshold_x': '2010.988624420', 'threshold_z': '2369.104782104', 'outward_x': '0.400828777', 'outward_z': '-0.916152985', 'shell_width': '20.522666992', 'shell_depth': '12.367448517', 'ground_storey_height': '3.766650015', 'upper_storey_height': '3.262122402', 'storeys': '3', 'door_width': '2.787333378', 'door_height': '2.876122066', 'door_local_x': '0.000000000', 'door_local_z': '6.183724259', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=72
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
