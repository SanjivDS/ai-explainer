"""Native teaching figures. Retrieval results derive from evidence/results.json."""
import json,hashlib
from pathlib import Path
from manim import *
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
SHEET=json.loads((HERE/'beat_sheet.json').read_text())
WORDS=json.loads((HERE/'mp3/words.json').read_text()) if (HERE/'mp3/words.json').exists() else {'beats':{}}
DATA=json.loads((HERE/'evidence/results.json').read_text())
BG='#FAF9F5';INK='#3D3929';ACC='#A34B31';PALE='#DAD5C9';MUTED='#625E52';WHITE='#FFFDF9'
def text(s,size=38,color=INK):
    with register_font(ROOT/'runtime/fonts/EB_Garamond/static/EBGaramond-Regular.ttf'):
        return Text(s,font='EB Garamond',font_size=size,color=color)
def box(s,w=2.6,h=.95,size=38):
    t=text(s,size)
    if t.width>w-.3:t.scale_to_fit_width(w-.3)
    return VGroup(RoundedRectangle(width=w,height=h,corner_radius=.1,stroke_color=PALE,stroke_width=2,fill_color=WHITE,fill_opacity=1),t)
def arrow(a,b,color=PALE,tip_ratio=.3):return Arrow(a,b,buff=.04,color=color,stroke_width=3,max_tip_length_to_length_ratio=tip_ratio)
def mathsvg(expr,width=6):
    path=HERE/'math'/f'{hashlib.sha256(expr.encode()).hexdigest()[:14]}.svg'
    if not path.exists():raise FileNotFoundError(f'Missing typeset equation asset: {path}')
    return SVGMobject(str(path)).set_width(width)
class Base(Scene):
    def setup(self):
        self.camera.background_color=BG;self.bid=self.__class__.__name__[:3]
        self.beat=next(b for b in SHEET['beats'] if b['beat_id']==self.bid);self.end=self.beat['actual_duration_s']
    def title(self,s):
        t=text(s,52).move_to([0,3.1,0])
        if t.width>12.2:t.scale_to_fit_width(12.2)
        self.add(t)
    def reveal(self,*m):self.play(LaggedStart(*[FadeIn(x,shift=UP*.06) for x in m],lag_ratio=.12),run_time=.45)
    def change(self,old,*new):
        self.play(*[FadeOut(x) for x in old],run_time=.2)
        self.reveal(*new)
    def cue(self,phrase):
        import re
        norm=lambda x:re.sub('[^a-z0-9]','',x.lower())
        target=[norm(x) for x in phrase.split()];words=WORDS['beats'][self.bid]
        for i in range(len(words)-len(target)+1):
            if [norm(x['text']) for x in words[i:i+len(target)]]==target:
                self.until(words[i]['startFrame']/24);return
        raise ValueError(f'Missing cue {self.bid}: {phrase}')
    def until(self,t):
        if t>self.renderer.time+.025:self.wait(t-self.renderer.time)
    def finish(self):self.until(self.end)
    def note(self,s,y=-2.9):
        t=text(s,32,MUTED).move_to([0,y,0]);self.reveal(t);return t


def formula(expr,y=0,width=8):
    return mathsvg(expr,width).move_to([0,y,0])

def matrix(rows,position,width=3):
    entries=VGroup(*[text(str(v).replace('-', '−'),40) for row in rows for v in row]).arrange_in_grid(rows=len(rows),cols=len(rows[0]),buff=(.65,.48))
    h=entries.height+.4;w=entries.width+.5
    left=VGroup(Line([-w/2,-h/2,0],[-w/2,h/2,0]),Line([-w/2,h/2,0],[-w/2+.15,h/2,0]),Line([-w/2,-h/2,0],[-w/2+.15,-h/2,0])).set_color(INK)
    right=left.copy().flip(UP,about_point=ORIGIN)
    return VGroup(entries,left,right).scale(1.05).move_to(position)


def chain(labels,y=0,width=3):
    nodes=VGroup(*[box(s,width,1.05,36) for s in labels]).arrange(RIGHT,buff=.65).move_to([0,y,0])
    links=VGroup(*[Arrow(a.get_right(),b.get_left(),buff=.04,color=ACC,stroke_width=3,max_tip_length_to_length_ratio=.3) for a,b in zip(nodes,nodes[1:])])
    return VGroup(nodes,links)

def bars(values,labels=('tea','coffee','juice'),y=.4,x=0):
    group=VGroup()
    for i,(v,label) in enumerate(zip(values,labels)):
        yy=y-i*1.05
        group.add(text(label,38).move_to([x-4.4,yy,0]))
        group.add(Line([x-3.2,yy-.3,0],[x+3.5,yy-.3,0],color=PALE))
        group.add(Rectangle(width=max(.02,v*6.7),height=.43,stroke_width=0,fill_color=ACC,fill_opacity=1).move_to([x-3.2+v*6.7/2,yy,0]))
        group.add(text(f'{v*100:.1f}%',36).move_to([x+4.5,yy,0]))
    return group


def label(s,pos,size=36,color=INK):return text(s,size,color).move_to([*pos,0])
def panel(lines,w=11,size=36,padding=.65):
    content=VGroup(*[text(s,size) for s in lines]).arrange(DOWN,aligned_edge=LEFT,buff=.28)
    if content.width>w-.7:content.scale_to_fit_width(w-.7)
    frame=RoundedRectangle(width=w,height=content.height+padding,corner_radius=.12,stroke_color=PALE,fill_color=WHITE,fill_opacity=1)
    return VGroup(frame,content)
def pulse(scene,a,b):
    dot=Dot(a,radius=.075,color=ACC);scene.add(dot);scene.play(dot.animate.move_to(b),run_time=.5);scene.remove(dot)


def mono(s,size=28):return Text(s,font='Menlo',font_size=size,color=INK)
def route(y=-2.35):
    return chain(['Retrieve','Augment','Generate'],y,2.6).scale(.86)
def source(scene,s):scene.note(s,-3.2)
def cardlines(lines,w=5.3,size=36):return panel(lines,w,size,padding=.5)

class B02_Scene(Base):
 def construct(self):
    self.title('Three Different Jobs')
    flow=chain(['Embedding','Vector database','Semantic search'],.9,3.5)
    self.reveal(flow[0][0]);self.cue('A vector database');self.reveal(flow[0][1],flow[1][0]);self.cue('Semantic search uses');self.reveal(flow[0][2],flow[1][1])
    self.reveal(label('Represent',(-4.15,-.25)),label('Store + retrieve',(0,-.25)),label('Rank relevance',(4.15,-.25)))
    self.cue('does not automatically');self.reveal(box('Useful meaning comes from the representation',11,1.15,40).move_to([0,-1.8,0]));self.finish()

class B03_Scene(Base):
 def construct(self):
    self.title('A Learned Representation')
    flow=chain(['Text','Encoder','Vector'],1.5,3.1);self.reveal(flow)
    self.cue('coordinates work together');coords=label('[ 0.12, −0.34, 0.81, … ]',(0,.25),46,ACC);self.reveal(coords)
    self.cue('two dimensional picture');self.change([coords],label('Conceptual 2D view · dimensions are not named',(0,-.05),34))
    dots=VGroup(*[Dot([x,y,0],radius=.10,color=ACC if i<3 else INK) for i,(x,y) in enumerate([(-3,-1.1),(-2.5,-1.4),(-2.9,-1.8),(1.8,-1.2),(2.3,-1.7),(3,-1.1)])]);self.reveal(dots)
    self.cue('teaching diagram');self.note('A schematic, not a measured projection',-2.65);self.finish()

class B04_Scene(Base):
 def construct(self):
    self.title('Build the Collection')
    page=panel(['HELP PAGE','Account recovery: reset your password.','If access is still blocked, contact support.'],10.7,37).move_to([0,.7,0]);self.reveal(page)
    self.cue('Each record');self.change([page],panel(['ID: help-07   ·   product: Atlas   ·   version: current','TEXT: Account recovery: reset your password.','VECTOR: [ … ]'],11,36).move_to([0,.7,0]))
    self.cue('Splitting should');self.reveal(box('Keep the instruction with its conditions',11,1.1,40).move_to([0,-1.8,0]));self.finish()

class B05_Scene(Base):
 def construct(self):
    self.title('Encode the Query')
    q=chain(['Question','Query encoder','Query vector'],1.2,3.25);self.reveal(q)
    self.cue('stored documents');d=chain(['Passages','Document encoder','Stored vectors'],-.55,3.25);self.reveal(d)
    self.cue('Equal vector length');self.note('Same length ≠ compatible space',-2.2)
    self.cue('Changing the embedding model');self.play(q[0][1].animate.set_stroke(ACC),d[0][1].animate.set_stroke(ACC),run_time=.5);self.finish()

class B06_Scene(Base):
 def construct(self):
    self.title('Measure the Angle')
    eq=formula(r'\mathrm{cosine}(q,d)=\frac{q\cdot d}{\|q\|\,\|d\|}',1.6,8.6);self.reveal(eq)
    origin=[-3,-1.35,0];u=arrow(origin,[-.2,-1.35,0],INK);v=arrow(origin,[-.76,.33,0],ACC)
    self.cue('measuring alignment');self.reveal(u,v,Arc(radius=.8,start_angle=0,angle=.6435,color=ACC,arc_center=origin));self.reveal(label('angle',(-1.6,-.9),32))
    self.cue('unit length vectors');self.reveal(panel(['Unit vectors:','dot product = cosine'],5.3,38).move_to([3,-.6,0]))
    self.cue('not a probability');self.note('Similarity score ≠ probability of correctness',-2.7);self.finish()

class B07_Scene(Base):
 def construct(self):
    self.title('A Tiny Executable Example')
    self.reveal(label('Constructed vectors · not model outputs',(0,2.15),32,MUTED))
    q=box('Query q = (1, 0)',8.8,.85,40).move_to([0,1.2,0]);self.reveal(q)
    rows=VGroup(*[box(f'{d["id"]} = ({d["vector"][0]:g}, {d["vector"][1]:g})',3.2,1,40) for d in DATA['documents']]).arrange(RIGHT,buff=.5).move_to([0,-.1,0])
    self.cue('Document A');self.reveal(rows[0]);self.cue('Document B');self.reveal(rows[1]);self.cue('Document C');self.reveal(rows[2])
    self.cue('executed Python example');scores=VGroup(*[label(f'cosine = {d["score"]:g}',(x,-1.45),42,ACC) for x,d in zip([-3.7,0,3.7],DATA['all'])]);self.reveal(scores);self.note('Unit lengths → dot products give the scores',-2.6);self.finish()

class B08_Scene(Base):
 def construct(self):
    self.title('Rank the Eligible Documents')
    rows=VGroup(*[box(s,10.6,.85,40) for s in ['A     0.8     old version','B     0.6     current version','C     0.0     current version']]).arrange(DOWN,buff=.3).move_to([0,.6,0]);self.reveal(rows)
    self.cue('Requiring the current version');self.play(rows[0].animate.set_opacity(.18),run_time=.5);self.reveal(label('Filter: version = current',(0,-1.65),40,ACC))
    self.cue('B becomes');self.play(rows[1][0].animate.set_stroke(ACC,width=4),run_time=.4)
    self.cue('invented vectors');self.note('Constructed geometry · eligibility is a separate rule',-2.7);self.finish()

class B09_Scene(Base):
 def construct(self):
    self.title('Search at Scale')
    pts=[(-4+i*1.6,-1+j*.95) for j in range(3) for i in range(6)]
    dots=VGroup(*[Dot([x,y,0],radius=.11,color=INK) for x,y in pts]);self.reveal(dots)
    caption=label('Exact baseline: score every eligible vector',(0,1.9),36);self.reveal(caption)
    self.play(LaggedStart(*[d.animate.set_color(ACC) for d in dots],lag_ratio=.07),run_time=1.1)
    self.cue('approximate nearest neighbor');self.play(dots.animate.set_color(INK),FadeOut(caption),run_time=.3)
    edges=VGroup(*[Line(dots[a].get_center(),dots[b].get_center(),color=PALE,stroke_width=2) for a,b in [(0,1),(1,7),(7,8),(8,14),(14,15),(15,16),(16,17),(2,8),(3,9),(9,15),(4,10),(10,16),(5,11),(11,17),(6,7),(12,13),(13,14)]]);self.add(edges);self.bring_to_front(dots);self.reveal(label('Graph sketch · approximate search',(0,1.9),36))
    self.cue('navigable graph');self.play(*[dots[i].animate.set_color(ACC) for i in [0,1,7,8,14]],run_time=.6)
    self.cue('trades some retrieval accuracy');self.note('May miss an exact nearest neighbor',-2.35);self.finish()

class B10_Scene(Base):
 def construct(self):
    self.title('Related Can Still Be Wrong')
    a=panel(['Resetting your password','unlocks access.'],10.4,43).move_to([0,1.4,0]);self.reveal(a)
    self.cue('does not unlock');b=panel(['Resetting your password','does not unlock access.'],10.4,43).move_to([0,-.85,0]);b[1][1].set_color(ACC);self.reveal(b)
    self.cue('Topic similarity alone');self.note('Same topic · opposite claims · hypothetical passages',-2.65)
    self.finish()

class B11_Scene(Base):
 def construct(self):
    self.title('Improve the Candidate List')
    a=box('Keyword: error code',5.1,1,38).move_to([-3,1.6,0]);b=box('Vector: related meaning',5.1,1,38).move_to([3,1.6,0]);self.reveal(a)
    self.cue('hybrid system');self.reveal(b)
    merge=box('Combined candidates',8,1,40).move_to([0,-.05,0]);self.reveal(merge,arrow(a.get_bottom(),merge.get_top()+LEFT*2,ACC),arrow(b.get_bottom(),merge.get_top()+RIGHT*2,ACC))
    self.cue('A reranker');self.change([merge],box('Reranker: query + each candidate',9.5,1,38).move_to([0,-.05,0]))
    self.cue('Evaluate the final');self.reveal(box('Judge results on representative questions',11,1,38).move_to([0,-1.8,0]));self.finish()

class B12_Scene(Base):
 def construct(self):
    self.title('Where RAG Fits')
    flow=chain(['Search','Document results'],.9,4.5);self.reveal(flow)
    self.cue('In a RAG system');self.change([flow],chain(['Passages','Model context','Answer'],.9,3.35))
    self.cue('remain separate');self.reveal(box('Retrieval and generation are separate stages',11,1.1,40).move_to([0,-.6,0]))
    self.cue('accurately');self.note('Check that the answer follows the evidence',-2.2);self.finish()
