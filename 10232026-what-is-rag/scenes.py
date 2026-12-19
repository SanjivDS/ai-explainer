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
    self.title('Retrieve. Augment. Generate.')
    flow=chain(['Retrieve','Augment','Generate'],.7,3.4)
    self.reveal(flow[0][0]);self.cue('Augment means');self.reveal(flow[0][1],flow[1][0]);self.cue('Generate means');self.reveal(flow[0][2],flow[1][1])
    self.reveal(label('Find passages',(-4.05,-.4),36),label('Build context',(0,-.4),36),label('Write answer',(4.05,-.4),36))
    self.cue('common document-based');self.reveal(box('Question + selected evidence → model input',10.8,1.1,40).move_to([0,-1.75,0]))
    self.cue('different jobs');pulse(self,flow[0][0].get_right(),flow[0][2].get_left());source(self,'Common document RAG · Lewis et al.; Anthropic');self.finish()

class B03_Scene(Base):
 def construct(self):
    self.title('The Answer Lives in the Manual')
    manual=cardlines(['ATLAS LAMP · MANUAL v2','Battery runtime: eight hours','Charging time: three hours'],6,40).move_to([-3.1,.9,0])
    self.reveal(manual)
    self.cue('Our question');q=cardlines(['QUESTION','How long does the Atlas','lamp take to charge?'],5.6,40).move_to([3.25,.9,0]);self.reveal(q)
    self.cue('different facts');self.play(manual[1][2].animate.set_color(ACC),run_time=.4)
    self.cue('supply');r=route();self.reveal(r);source(self,'Constructed manual · no model response shown');self.finish()

class B04_Scene(Base):
 def construct(self):
    self.title('Prepare a Searchable Collection')
    full=box('Manual + shipping + other products',10.8,1,42).move_to([0,1.8,0]);self.reveal(full)
    self.cue('chunks');chunks=VGroup(*[box(s,3.45,1.25,36) for s in ['A1 · Battery\nAtlas · v2','A2 · Shipping\nAtlas · v2','B1 · Battery\nBeacon · v1']]).arrange(RIGHT,buff=.4).move_to([0,.05,0]);self.reveal(chunks)
    self.cue('only three hours');self.reveal(label('“Three hours” needs a product + purpose',(0,-1.15),38,ACC))
    self.cue('index helps');idx=box('Search index · source IDs preserved',10.8,1,40).move_to([0,-2.25,0]);self.reveal(idx);source(self,'Chunk context · Anthropic; constructed corpus');self.finish()

class B05_Scene(Base):
 def construct(self):
    self.title('Find Candidates Two Ways')
    a=cardlines(['KEYWORD SEARCH','Atlas ↔ Atlas','Exact product term'],5.4,40).move_to([-3,.75,0]);b=cardlines(['EMBEDDING SEARCH','charge ↔ recharge','Related meaning'],5.4,40).move_to([3,.75,0]);self.reveal(a)
    self.cue('Embedding search');self.reveal(b)
    self.cue('combine both');out=box('Combine + deduplicate candidates',8.2,1,40).move_to([0,-1.65,0]);self.reveal(out,arrow(a.get_bottom(),out.get_top()+LEFT*2,ACC),arrow(b.get_bottom(),out.get_top()+RIGHT*2,INK))
    self.cue('proves');source(self,'Schematic · relevance is not proof · Anthropic');self.finish()

class B06_Scene(Base):
 def construct(self):
    self.title('A Tiny Retriever, Executed')
    snippet=VGroup(mono('def score(text):',30),mono(' return len(terms(query)',27),mono('            & terms(text))',27)).arrange(DOWN,aligned_edge=LEFT,buff=.25).move_to([-3.15,.65,0])
    # Exact executed score function, wrapped for the teaching view.
    snippet[1].shift(RIGHT*.15);snippet[2].shift(RIGHT*.35)
    self.reveal(snippet)
    ranks=VGroup(*[box(f'{r["id"]}     shared terms: {r["score"]}',5.1,.85,38) for r in DATA['ranked']]).arrange(DOWN,buff=.32).move_to([3.2,.65,0])
    self.cue('Atlas battery');self.reveal(ranks[0]);ranks[0][1].set_color(ACC)
    self.cue('shipping passage');self.reveal(ranks[1:])
    self.cue('executed keyword toy');self.reveal(box('A1 matched: atlas · charge · lamp',10.9,1,40).move_to([0,-1.8,0]));source(self,'Recorded Python result · lexical toy, not semantic search');self.finish()

class B07_Scene(Base):
 def construct(self):
    self.title('Assemble the Model Input')
    instructions=cardlines(['INSTRUCTION: Use evidence. Cite its ID.','If unsupported: insufficient evidence.'],11,36).move_to([0,1.55,0]);self.reveal(instructions)
    self.cue('source identifier');evidence=cardlines(['EVIDENCE · [A1] Atlas manual v2','The Atlas lamp takes three hours to charge.'],11,36).move_to([0,-.5,0]);self.reveal(evidence)
    self.cue('changes the input');q=box('QUESTION: How long does the Atlas lamp take to charge?',11,1,36).move_to([0,-2.1,0]);self.reveal(q)
    self.cue('Some RAG systems');source(self,'Assembled prompt excerpt · inference weights unchanged');self.finish()

class B08_Scene(Base):
 def construct(self):
    self.title('Trace the Claim to Its Source')
    answer=cardlines(['EXPECTED ANSWER · NOT MODEL OUTPUT','The Atlas lamp takes three hours','to charge. [A1]'],11,40).move_to([0,1.45,0]);self.reveal(answer)
    self.cue('Follow the link');passage=cardlines(['[A1] Atlas lamp manual v2','The Atlas lamp takes three hours to charge.'],11,38).move_to([0,-1.05,0]);self.reveal(passage,arrow(answer.get_bottom(),passage.get_top(),ACC))
    self.cue('connection');self.play(passage[1][1].animate.set_color(ACC),run_time=.4)
    self.cue('presence alone');source(self,'Citation present ≠ claim verified · constructed answer key');self.finish()

class B09_Scene(Base):
 def construct(self):
    self.title('Remove the Supporting Passage')
    initial=VGroup(*[box(s,3.3,.9,40) for s in ['A1 · Battery','A2 · Shipping','B1 · Beacon']]).arrange(RIGHT,buff=.5).move_to([0,1.65,0]);self.reveal(initial)
    self.cue('remove');self.play(FadeOut(initial[0],shift=DOWN*.2),run_time=.5)
    self.cue('remaining material');rows=cardlines(['A2 → score 2 · shipping','B1 → score 2 · another product'],9,42).move_to([0,-.05,0]);self.reveal(rows)
    self.cue('insufficient evidence');out=box('Expected: insufficient evidence',10.8,1,44).move_to([0,-1.65,0]);out[1].set_color(ACC);self.reveal(out)
    self.cue('correct passage separately');self.change([rows],box('Diagnostic test: restore A1 as correct context',11,1,38).move_to([0,-.05,0]))
    source(self,'Retrieval executed · abstention is expected behavior');self.finish()

class B10_Scene(Base):
 def construct(self):
    self.title('Relevant Can Still Be Outdated')
    old=cardlines(['ARCHIVED · ATLAS v1','Charging: five hours'],5.4,42).move_to([-3,.8,0]);new=cardlines(['CURRENT · ATLAS v2','Charging: three hours'],5.4,42).move_to([3,.8,0]);self.reveal(old)
    self.cue('version two');self.reveal(new)
    self.cue('which policy');self.play(new[0].animate.set_stroke(ACC,width=4),run_time=.4)
    self.cue('update');flow=chain(['Source revision','Refresh index','Retrieve v2'],-1.5,3.35);self.reveal(flow);pulse(self,flow[0][0].get_right(),flow[0][2].get_left())
    source(self,'Constructed version conflict · freshness requires maintenance');self.finish()

class B11_Scene(Base):
 def construct(self):
    self.title('Test Retrieval and the Answer')
    tests=VGroup(*[box(s,3.4,.95,36) for s in ['Answer present','Answer absent','Sources conflict']]).arrange(RIGHT,buff=.45).move_to([0,1.55,0]);self.reveal(tests[0])
    left=cardlines(['RETRIEVAL CHECK','Needed passage found?'],5.4,40).move_to([-3,-.15,0]);right=panel(['ANSWER CHECK','Claims supported?','Citations correct?'],5.4,34,padding=.3).move_to([3,-.15,0])
    self.cue('whether retrieval');self.reveal(left);self.cue('whether the answer');self.reveal(right)
    self.cue('cannot answer');self.reveal(tests[1]);self.cue('conflicting documents');self.reveal(tests[2])
    self.cue('fluent response');self.reveal(box('Unknown acknowledged?  ·  Verify, do not invent scores',11,1,36).move_to([0,-2.05,0]));source(self,'Authored evaluation protocol · no benchmark results claimed');self.finish()

class B12_Scene(Base):
 def construct(self):
    self.title('Use Retrieval When the Task Needs It')
    a=box('Large / changing collection → retrieve',11,1.05,42).move_to([0,1.5,0]);self.reveal(a)
    self.cue('short document');b=box('Short supplied document → direct context',11,1.05,42).move_to([0,0,0]);self.reveal(b)
    self.cue('Creative drafting');self.change([b],box('Creative drafting → lookup optional',11,1.05,42).move_to([0,0,0]))
    self.cue('private documents');self.change([a],box('Private collection → permission filter',11,1.05,42).move_to([0,1.5,0]))
    self.reveal(box('Authorized passages only → model context',11,1.05,40).move_to([0,-1.5,0]));source(self,'Task-dependent choice · Anthropic; Microsoft');self.finish()
