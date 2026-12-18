# Redessine l'icône Istiqama en vectoriel (1024 px, sans transparence) et l'écran de démarrage.
import cairocffi as cairo, sys
BG=(12,21,17); TILE=(19,36,27); OUT=(62,111,82); INN=(102,194,137); ALIF=(135,229,165)
def rgb(c): return tuple(v/255 for v in c)
def rrect(ctx,x,y,w,h,r):
    ctx.new_sub_path(); import math
    ctx.arc(x+w-r,y+r,r,-math.pi/2,0); ctx.arc(x+w-r,y+h-r,r,0,math.pi/2)
    ctx.arc(x+r,y+h-r,r,math.pi/2,math.pi); ctx.arc(x+r,y+r,r,math.pi,3*math.pi/2); ctx.close_path()
def emblem(ctx):
    # coordonnées mesurées sur l'icône 512 d'origine
    rrect(ctx,49,49,414,414,100); ctx.set_source_rgb(*rgb(TILE)); ctx.fill_preserve(); ctx.set_source_rgb(*rgb(OUT)); ctx.set_line_width(6); ctx.stroke()
    rrect(ctx,113.5,113.5,285,285,32); ctx.set_source_rgb(*rgb(INN)); ctx.set_line_width(11); ctx.stroke()
    ctx.move_to(266,165); ctx.curve_to(252,163,239,171,239.5,183); ctx.line_to(244,238); ctx.line_to(251,338.5); ctx.line_to(266.5,336.5)
    ctx.line_to(267.5,203); ctx.line_to(276,196); ctx.curve_to(272,184,271,168,266,165); ctx.close_path()
    ctx.set_source_rgb(*rgb(ALIF)); ctx.fill()
def icon(path,size):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,size,size); ctx=cairo.Context(s); ctx.set_source_rgb(*rgb(BG)); ctx.paint()
    ctx.scale(size/512,size/512); emblem(ctx); s.write_to_png(path)
def splash(path,size=2732,emblem_px=560):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,size,size); ctx=cairo.Context(s); ctx.set_source_rgb(*rgb(BG)); ctx.paint()
    k=emblem_px/414; ctx.translate(size/2-256*k,size/2-256*k); ctx.scale(k,k); emblem(ctx); s.write_to_png(path)
icon('resources/icon-1024.png',1024)
splash('resources/splash-2732.png')
print('ok')
