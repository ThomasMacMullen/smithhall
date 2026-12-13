"""Reusable low-poly furnishings, with clear entry aisles."""
from ursina import color

def furnish(block, finish, wall_clock):
    wood=color.rgb32(145,115,85)
    steel=color.rgb32(75,85,90)
    beige=color.rgb32(205,195,172)
    blue=color.rgb32(55,78,100)
    def desk(x,z,w=1.6):
        finish(block((x,.76,z),(w,.12,.8),wood),'desk_laminate')
        block((x,.705,z),(w-.02,.045,.78),steel,collider=None)
        for dx in (-w/2+.12,w/2-.12):
            finish(block((x+dx,.35,z),(.12,.7,.65),steel), 'painted_metal')
    def chair(x,z):
        finish(block((x,.42,z),(.55,.14,.55),blue), 'fabric_blue')
        finish(block((x,.75,z+.25),(.55,.65,.10),blue), 'fabric_blue')
        finish(block((x,.2,z),(.12,.4,.12),steel), 'painted_metal')
        for dx in (-.20,.20):
            for dz in (-.20,.20):
                block((x+dx,.18,z+dz),(.045,.36,.045),steel,collider=None)
    def computer(x,z):
        finish(block((x,.99,z-.17),(.46,.35,.38),beige), 'plastic_dark')
        block((x,1.02,z+.035),(.37,.25,.025),color.rgb32(28,48,43),collider=None)
        block((x+.16,.86,z+.04),(.025,.018,.008),color.rgb32(90,160,85),collider=None)
        block((x,.85,z+.24),(.44,.04,.16),beige,collider=None)
        finish(block((x+.58,1.04,z-.15),(.20,.46,.38),beige), 'plastic_dark')
    def shelf(x,z):
        for y in (.15,.7,1.25,1.8):
            block((x,y,z),(1.5,.10,.42),wood)
        for dx in (-.72,.72):
            block((x+dx,.95,z),(.10,1.9,.42),wood)
        for dx in (-.45,0,.45):
            block((x+dx,.91,z),(.32,.32,.32),beige)
    for x,z in ((23,6),(17,11),(5,6),(-45,4),(-39.5,8.2),(-32,7.5)):
        desk(x,z)
        chair(x,z+1)
        computer(x,z)
    for x,z in ((23,13),(5,13),(-44,8.8),(-38,-8)):
        shelf(x,z)
    # Computer laboratory and two classrooms; preserve central aisles.
    for xs,zs,pc in (((-13,-9,-5),(7,11),True),
                     ((-27,-23,-19),(7,11),False),
                     ((6,11,19,24),(-8,-12),False)):
        for x in xs:
            for z in zs:
                desk(x,z)
                chair(x,z+1)
                if pc: computer(x,z)
    for x in (-11,-7,-3):
        desk(x,-10,2)
        chair(x,-8.9)
    # Conference table and chairs in 190; leave the entry trigger clear.
    finish(block((35,.78,-11),(3.1,.15,6),wood),'desk_laminate')
    for z in (-13,-9):
        block((35,.36,z),(2,.72,.25),steel)
    for z in (-13.5,-12,-10.5,-9):
        for x in (32.8,37.2):
            chair(x,z)
    block((35,2.1,-15.8),(5,1.4,.08),beige,collider=None)
    # Conference-room agenda and wall clock, decorative only.
    block((35,.864,-9.1),(.22,.012,.30),color.rgb32(235,230,210),collider=None)
    for dz in (-.08,0,.08):
        block((35,.872,-9.1+dz),(.15,.004,.012),steel,collider=None)
    wall_clock(38.5,2.65,-15.72,180)
    # Waiting bench and waste bins against uninterrupted hallway walls.
    block((-40,.45,-1.65),(2.1,.16,.65),wood)
    for x in (-40.8,-39.2):
        block((x,.22,-1.65),(.12,.44,.5),steel)
    for x,z in ((-17,2.35),(27,-2.35)):
        finish(block((x,.42,z),(.48,.84,.48),steel), 'plastic_dark')
        block((x,.85,z),(.50,.035,.50),steel,collider=None)
        block((x,.872,z),(.33,.012,.33),color.rgb32(20,24,26),collider=None)
