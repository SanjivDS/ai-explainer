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
    self.title('Preparation and Question Time')
    self.reveal(label('PREPARATION',(0,2.05),30,MUTED))
    prep=chain(['Documents','Chunks','Search index'],1,3.2);self.reveal(prep)
    self.cue('At question time');self.reveal(label('QUESTION TIME',(0,-.25),30,MUTED))
    live=chain(['Retrieve','Context','Generate'],-1.3,3.2);self.reveal(live)
    self.cue('neighboring material');self.note('Preparation refreshes sources · retrieval selects evidence',-2.7);self.finish()

class B03_Scene(Base):
 def construct(self):
    self.title('The Source and the Question')
    a=panel(['ATLAS · RESET · CURRENT','To reset Atlas, hold its button for ten seconds.'],11,38).move_to([0,1.45,0]);self.reveal(a)
    self.cue('This works only');b=panel(['This works only in offline mode','and preserves saved settings.'],11,38).move_to([0,-.8,0]);self.reveal(b)
    self.cue('preserves carries');self.play(b[1][1].animate.set_color(ACC),run_time=.4)
    self.note('Fictional manual · question: offline reset, settings preserved?',-2.65);self.finish()

class B04_Scene(Base):
 def construct(self):
    self.title('A Boundary Can Break the Meaning')
    a=panel(['A1a · To reset Atlas,','hold its button for ten seconds.'],5.65,35).move_to([-3.05,.8,0]);b=panel(['A1b · This works only in offline','mode and preserves saved settings.'],5.65,35).move_to([3.05,.8,0]);self.reveal(a,b)
    divider=DashedLine([0,2,0],[0,-.9,0],color=ACC);self.reveal(divider)
    self.cue('first chunk');self.reveal(label('Missing condition',(-3.05,-.75),36,ACC))
    self.cue('second starts');self.reveal(label('“This” refers to what?',(3.05,-.75),36,ACC))
    self.cue('Neither is');self.reveal(box('One retrieved fragment may not support the answer',11,1,38).move_to([0,-2.1,0]));self.finish()

class B05_Scene(Base):
 def construct(self):
    self.title('Preserve the Unit of Meaning')
    a=panel(['[A1] Atlas · current · Reset','To reset Atlas, hold its button for ten seconds.','This works only in offline mode and preserves saved settings.'],11.5,34).move_to([0,1,0]);self.reveal(a)
    self.cue('Longer documents');left=box('Chunk 1 · shared boundary',5.1,.85,34).move_to([-2.8,-1.25,0]);right=box('shared boundary · Chunk 2',5.1,.85,34).move_to([2.8,-1.25,0]);self.reveal(left,right)
    self.cue('also repeats text');self.change([left,right],box('Overlap preserves context · also repeats text',11,1,38).move_to([0,-1.25,0]))
    self.cue('test whether');self.note('Test on actual questions · no universal chunk size',-2.7);self.finish()

class B06_Scene(Base):
 def construct(self):
    self.title('Index and Retrieve')
    flow=chain(['Chunks','Search index','Candidates'],1.15,3.3);self.reveal(flow)
    self.cue('lexical matching');self.reveal(label('Lexical / dense / hybrid',(0,-.1),40))
    self.cue('Metadata can');f=box('Eligible: product + version + source access',11,1,38).move_to([0,-1.3,0]);self.reveal(f)
    self.cue('A reranker');self.change([f],box('Optional reranker: query + passage pairs',11,1,38).move_to([0,-1.3,0]));self.note('Candidates still need selection',-2.7);self.finish()

class B07_Scene(Base):
 def construct(self):
    self.title('A Retriever We Can Inspect')
    self.reveal(label('Executed keyword-overlap toy · not BM25 or embeddings',(0,2.15),30,MUTED))
    terms=box('atlas · reset · offline · settings',10.4,1,42).move_to([0,1.15,0]);self.reveal(terms)
    self.cue('bad split');bad=panel(['Sentence split: A1a = 2     A1b = 2','Tie-break → A1a (condition missing)'],10.8,38).move_to([0,-.55,0]);self.reveal(bad)
    self.cue('Keeping the passage together');good=panel(['Whole passage A1 = 4','Atlas update passage A2 = 1'],10.8,40).move_to([0,-.55,0]);self.change([bad],good)
    self.cue('transparent toy');self.note('Scores from evidence/pipeline.py · fixed query terms',-2.65);self.finish()

class B08_Scene(Base):
 def construct(self):
    self.title('Candidates Are Not Yet Context')
    a=box('A1 · Reset · score 4',5.1,1,40).move_to([-3,1.1,0]);b=box('A2 · Updates · score 1',5.1,1,40).move_to([3,1.1,0]);self.reveal(a,b)
    self.cue('select the highest');selected=box('SELECTED CONTEXT · A1',9,1,42).move_to([0,-.65,0]);self.reveal(selected,arrow(a.get_bottom(),selected.get_top()+LEFT*2,ACC));self.play(b.animate.set_opacity(.25),run_time=.3)
    self.cue('larger system');self.note('Rerank · deduplicate · check evidence coverage',-2.3);self.finish()

class B09_Scene(Base):
 def construct(self):
    self.title('Assemble the Actual Prompt')
    a=panel(['INSTRUCTIONS','Answer using the evidence. Cite source IDs.','If unsupported, say insufficient evidence.'],11.5,37).move_to([0,.65,0]);self.reveal(a)
    self.cue('evidence section');b=panel(['EVIDENCE · [A1] Atlas / current / Reset','To reset Atlas, hold its button for ten seconds.','This works only in offline mode and preserves saved settings.'],11.5,34).move_to([0,.65,0]);self.change([a],b)
    self.cue('question follows');c=panel(['QUESTION','Can I reset Atlas offline without losing saved settings?'],11.5,38).move_to([0,.65,0]);self.change([b],c)
    self.cue('actually assembles');self.reveal(box('Instructions + evidence [A1] + question',11,1,38).move_to([0,-1.55,0]))
    self.note('Exact excerpts · complete prompt saved with the example',-2.7);self.finish()

class B10_Scene(Base):
 def construct(self):
    self.title('Spend Context Carefully')
    tray=VGroup(*[box(s,w,1.5,34) for s,w in [('Instructions\n+ question',3.1),('Selected\nevidence',4.4),('Answer\nreserve',3.1)]]).arrange(RIGHT,buff=.2).move_to([0,1.15,0]);self.reveal(tray)
    self.reveal(label('Conceptual budget · no token counts implied',(0,.05),31,MUTED))
    self.cue('repeated or weakly');duplicates=box('Remove duplicate or weak evidence',11,1,40).move_to([0,-1.25,0]);self.reveal(duplicates)
    self.cue('Test your own');self.note('Capacity does not guarantee effective use',-2.65);self.finish()

class B11_Scene(Base):
 def construct(self):
    self.title('Generate, Then Check the Claim')
    self.reveal(label('Authored answer target · not model output',(0,2.15),32,MUTED))
    answer=panel(['Yes. In offline mode, hold the Atlas button for ten seconds;','the reset preserves saved settings. [A1]'],11.5,35).move_to([0,.8,0]);self.reveal(answer)
    self.cue('citation points');evidence=panel(['[A1] This works only in offline mode','and preserves saved settings.'],11,37).move_to([0,-1.6,0]);self.reveal(evidence,arrow(answer.get_bottom(),evidence.get_top(),ACC))
    self.cue('supports the condition');self.play(evidence[1].animate.set_color(ACC),run_time=.4);self.finish()

class B12_Scene(Base):
 def construct(self):
    self.title('Remove the Evidence')
    records=VGroup(box('A1 · Reset',4.5,1,42),box('A2 · Updates',4.5,1,42)).arrange(RIGHT,buff=.7).move_to([0,1.3,0]);self.reveal(records)
    self.cue('remove A1');self.play(FadeOut(records[0]),run_time=.4)
    self.cue('update passage');e=panel(['Retrieved: A2','Keep Atlas online to install updates.'],11,39).move_to([0,-.35,0]);self.reveal(e)
    self.cue('expected behavior');self.reveal(box('Expected: insufficient evidence',11,1,42).move_to([0,-2.05,0]));self.finish()

class B13_Scene(Base):
 def construct(self):
    self.title('Locate the Failing Stage')
    steps=VGroup(*[box(s,2.55,1.5,33) for s in ['Chunk\npreserves fact?','Retrieval\nfinds it?','Context\nkeeps it?','Answer\nuses it?']]).arrange(RIGHT,buff=.3).move_to([0,1.05,0]);self.reveal(steps[0])
    self.cue('Did retrieval');self.reveal(steps[1]);self.cue('Did context');self.reveal(steps[2]);self.cue('Did generation');self.reveal(steps[3])
    self.cue('As a diagnostic');self.reveal(box('Diagnostic: supply the correct passage directly',11.4,1.1,38).move_to([0,-.75,0]))
    self.cue('If it improves');self.note('Improves → inspect retrieval and selection',-2.35);self.finish()
