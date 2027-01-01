#!/usr/bin/env bash
# Rebuilds every image in website/ from the 3D scene. Takes several hours on 4 CPU cores.
# Needs: pip install bpy==5.2.6 pillow   (bpy is Blender as a Python package)
set -euo pipefail
cd "$(dirname "$0")"
PY=${PY:-python3}
mkdir -p renders
# Free CC0 models, textures and skies from Poly Haven
$PY fetch.py 8k h:lighthouse_top
$PY fetch.py 4k h:kloppenheim_06_puresky m:alarm_clock_01 m:book_encyclopedia_set_01 m:brass_candleholders m:brass_goblets m:brass_vase_01 m:brass_vase_03 m:ceramic_vase_01 m:ceramic_vase_02 m:ceramic_vase_03 m:ceramic_vase_04 m:coffee_table_round_01 m:horse_statue_01 m:island_tree_01 m:island_tree_02 m:jug_01 m:mid_century_lounge_chair m:modern_arm_chair_01 m:modern_ceiling_lamp_01 m:modern_wooden_cabinet m:outdoor_table_chair_set_01 m:potted_plant_01 m:potted_plant_02 m:potted_plant_04 m:shrub_03 m:side_table_01 m:side_table_tall_01 m:tree_small_02 m:wicker_basket_01 m:wooden_bowl_01 m:wooden_cutting_board m:wooden_stool_01 t:aerial_grass_rock t:coast_sand_01 t:concrete_wall_008 t:curly_teddy_natural t:european_walnut_veneer_04 t:herringbone_parquet t:laminate_floor_02 t:leafy_grass t:long_white_tiles t:marble_01 t:oak_veneer_01 t:plastered_wall_04 t:poly_wool_herringbone t:rectangular_paving t:ribbed_corduroy t:rough_linen t:white_stucco
# The cloth-simulated cushions and bedding are included as soft_*.blend.
# To simulate them again: $PY cloth.py bags; $PY cloth.py bed
$PY apt.py -- final doll 2000 1500 48 doll.png > renders/doll.log
$PY tower.py -- 0 60 1 1440 810 10 t_ > renders/tower.log
for r in living bedroom bathroom kitchen terrace; do $PY apt.py -- final p_$r 5120 2560 28 $r.png; done
$PY apt2.py -- final doll 2000 1500 48 s_doll.png > renders/s_doll.log
for r in living kitchen bedroom bathroom balcony; do $PY apt2.py -- final p_$r 5120 2560 28 s_$r.png; done
# The website: how far away each surface is, the two moving shots, the facade and the materials
for r in living kitchen bedroom bathroom terrace; do $PY depth.py -- apt $r ${r}_depth.png; done
for r in living kitchen bedroom bathroom balcony; do $PY depth.py -- apt2 $r s_${r}_depth.png; done
$PY film.py -- evening 0 16 1 1600 900 14 e_
$PY film.py -- flight 0 72 1 1600 900 10 f_
# How far away everything is in each of those frames, so the website can draw the movement between them
for k in flight evening tower; do $PY flow.py -- $k; done
# The resort as seen from each home, then placed in that home's windows
$PY outside.py -- penthouse 5120 9; $PY outside.py -- shoreline 5120 9
mkdir -p renders/old
for r in living kitchen bedroom bathroom terrace; do cp renders/$r.png renders/old/; $PY window.py -- apt $r 28; done
for r in living kitchen bedroom bathroom balcony; do cp renders/s_$r.png renders/old/; $PY window.py -- apt2 $r 28; done
$PY stills.py -- facade > renders/facade.log
$PY stills.py -- apt; $PY stills.py -- apt2
$PY pack.py
