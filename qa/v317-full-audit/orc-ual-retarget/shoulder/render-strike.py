import bpy,sys
from pathlib import Path
from mathutils import Vector
src,od=sys.argv[sys.argv.index('--')+1:];o=Path(od);o.mkdir(exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=src)
r=bpy.data.objects['Ork_Rig'];s=bpy.context.scene
hero=bpy.data.objects['Ork_Renkli_Mesh']
attrs=hero.data.color_attributes.active_color
for e in attrs.data:
 a,b,c,d=e.color;g=.213*a+.715*b+.072*c;weight=.19 if max(a,b,c)-min(a,b,c)>.033 else .08
 def lift(v):return min(.92,max(0,(.88*v+.12*v**.79)*1.10+(v-g)*weight))
 e.color=lift(a),lift(b),lift(c),d
for ob in [ob for ob in s.objects if ob.name.startswith('Kilic_')]:
 if ob.data.color_attributes.active_color:continue
 ca=ob.data.color_attributes.new(name='SteelPreview',type='FLOAT_COLOR',domain='POINT')
 col=(.51,.66,.73) if ob.name.startswith('Kilic_Agiz') else (.62,.28,.06) if ('Balcak' in ob.name or 'Basi' in ob.name) else (.13,.044,.025)
 for v in ca.data:v.color=(*col,1)
 ob.data.color_attributes.active_color=ca
s.render.engine='BLENDER_WORKBENCH';s.render.resolution_x=256;s.render.resolution_y=256;s.render.resolution_percentage=100;s.render.film_transparent=True
sh=s.display.shading;sh.light='STUDIO';sh.color_type='VERTEX';sh.show_cavity=True;sh.cavity_type='BOTH';sh.show_shadows=True
s.view_settings.exposure=.77
a=bpy.data.cameras.new('ArenaQA');c=bpy.data.objects.new('ArenaQA',a);s.collection.objects.link(c);s.camera=c;a.type='ORTHO';a.ortho_scale=1.36
center=Vector((0,-.025,.44));c.location=Vector((1.42,-2.25,1.30)); c.rotation_euler=(center-c.location).to_track_quat('-Z','Y').to_euler()
s.render.image_settings.color_mode='RGBA';s.render.image_settings.file_format='PNG'
a0,a1=bpy.data.actions['Ork_Strike'].frame_range
for clip,frames in [('Strike',[round(a0+(a1-a0)*i/8) for i in range(8)])]:
 r.animation_data.action=bpy.data.actions['Ork_'+clip]
 for idx,f in enumerate(frames):
  s.frame_set(f);bpy.context.view_layer.update()
  s.render.filepath=str(o/f'{clip}-{idx:02}.png');bpy.ops.render.render(write_still=True)
