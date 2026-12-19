"""Native teaching figures. Decoding calculations derive from evidence/results.json."""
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

class B02_Scene(Base):
 def construct(self):
    self.title('The Generation Loop')
    top=chain(['Prompt → token IDs','Model','Vocabulary scores'],1.2,3.25)
    bottom=chain(['Extended context','Append token','Choose token'],-1.1,3.25)
    # Bottom flow runs right to left.
    bottom[1].become(VGroup(*[arrow(b.get_left(),a.get_right(),ACC) for a,b in zip(bottom[0],bottom[0][1:])]))
    self.reveal(top[0][0]);self.cue('Next');self.reveal(top[0][1],top[0][2],top[1])
    self.cue('choose');self.reveal(bottom[0][2],arrow(top[0][2].get_bottom(),bottom[0][2].get_top(),ACC))
    self.cue('Append');self.reveal(bottom[0][1],bottom[0][0],bottom[1])
    self.reveal(arrow(bottom[0][0].get_top(),top[0][0].get_bottom(),ACC));self.note('Predict → choose → append → repeat');self.finish()

class B03_Scene(Base):
 def construct(self):
    self.title('Tokens Into Scores')
    tokens=VGroup(*[box(s,2.4) for s in ['word','subword','punctuation']]).arrange(RIGHT,buff=.5).move_to([0,1.7,0]);self.reveal(tokens)
    self.cue('embeddings');flow=chain(['Embeddings','Causal Transformer','Last-position vector'],.05,3.35);self.reveal(flow)
    self.cue('output layer');out=box('Output layer → one logit per vocabulary token',10.6,1.05,38).move_to([0,-1.8,0]);self.reveal(out,arrow(flow[0][2].get_bottom(),out.get_top(),ACC));self.finish()

class B04_Scene(Base):
 def construct(self):
    self.title('A Tiny Vocabulary');self.reveal(box('I would like',6).move_to([0,1.7,0]))
    chips=VGroup(*[box('[space] '+s,3,1.05,34) for s in ['tea','coffee','juice']]).arrange(RIGHT,buff=.6).move_to([0,.15,0]);self.reveal(chips)
    self.cue('scores');nums=VGroup(*[text(str(v),64,ACC).move_to([x,-1.4,0]) for x,v in zip([-3.6,0,3.6],DATA['logits'])]);self.reveal(nums)
    self.note('Constructed vocabulary · [space] marks a leading space');self.finish()

class B05_Scene(Base):
 def construct(self):
    self.title('Scores Become Probabilities')
    f=formula(r'p_i=\frac{\exp(z_i)}{\sum_j\exp(z_j)}',1.65,4.6);self.reveal(f)
    glossary=text('z: score    p: probability    i, j: candidate indices',34).move_to([0,.25,0]);self.reveal(glossary)
    self.cue('Exponentiate');calc=formula(r'[e^2,e^1,e^0]\approx[7.389,2.718,1]',-1.3,9);self.reveal(calc)
    self.cue('Tea receives');self.play(FadeOut(glossary),FadeOut(calc),f.animate.scale(.7).move_to([0,2,0]),run_time=.4)
    self.reveal(bars(DATA['probabilities'],y=.7));self.note('Constructed scores · probabilities sum to 1');self.finish()

class B06_Scene(Base):
 def construct(self):
    self.title('Greedy or Sampled')
    greedy=VGroup(text('GREEDY',40),box('tea',4,1.1),text('largest probability',34)).arrange(DOWN,buff=.4).move_to([-3.5,.5,0]);self.reveal(greedy)
    self.cue('Sampling');heading=text('SAMPLING',40).move_to([3.2,1.6,0]);self.reveal(heading)
    start=.25;width=5.9;parts=VGroup();mass=0
    for prob,name in zip(DATA['probabilities'],['tea','coffee','juice']):
        rect=Rectangle(width=prob*width,height=.65,stroke_color=BG,stroke_width=3,fill_color=ACC,fill_opacity=1 if name=='coffee' else .45).move_to([start+width*(mass+prob/2),.35,0]);parts.add(rect);mass+=prob
    self.reveal(parts,text('0',32).move_to([start,-.3,0]),text('1',32).move_to([start+width,-.3,0]))
    self.cue('zero point eight');mark=arrow([start+width*.8,-1.05,0],[start+width*.8,0,0],INK);self.reveal(mark,text('draw 0.800 → coffee',36).move_to([3.2,-1.65,0]));self.note('Same probabilities · different selection rules');self.finish()

class B07_Scene(Base):
 def construct(self):
    self.title('Append and Predict Again')
    prefix=box('I would like',5).move_to([-1.5,1.5,0]);token=box('coffee',2.4).move_to([3,1.5,0]);self.reveal(prefix,token)
    self.cue('extended context');joined=box('I would like coffee',9).move_to([0,1.5,0]);self.change([prefix,token],joined)
    flow=chain(['New context','Same model weights','Fresh scores'],-.3,3.35);self.reveal(flow)
    self.cue('keeping');self.note('Context changes · learned weights stay fixed');self.finish()

class B08_Scene(Base):
 def construct(self):
    self.title('Temperature Changes the Distribution')
    f=formula(r'p_i(T)=\frac{\exp(z_i/T)}{\sum_j\exp(z_j/T)},\quad T>0',1.85,7.8);self.reveal(f)
    chart=bars(DATA['probabilities'],y=.5);label=text('T = 1',38).move_to([0,-2.9,0]);self.reveal(chart,label)
    self.cue('one half');self.play(Transform(chart,bars(DATA['temperature_0.5'],y=.5)),Transform(label,text('T = 0.5 · sharper',38).move_to([0,-2.9,0])),run_time=.65)
    self.cue('Raising');self.play(Transform(chart,bars(DATA['temperature_2'],y=.5)),Transform(label,text('T = 2 · flatter',38).move_to([0,-2.9,0])),run_time=.65);self.finish()

class B09_Scene(Base):
 def construct(self):
    self.title('Top-p Keeps a Probability Budget')
    chart=bars(DATA['probabilities'],y=1.6);self.reveal(chart)
    note=text('Top-p = 0.8 · temperature = 1',36).move_to([0,-2.5,0]);self.reveal(note)
    self.cue('tea alone');n1=text('tea: 0.665 < 0.8',37,ACC).move_to([0,-1.8,0]);self.reveal(n1)
    self.cue('Adding coffee');n2=text('tea + coffee: 0.910 ≥ 0.8',37,ACC).move_to([0,-1.8,0]);self.change([n1],n2)
    self.cue('Renormalizing');new=bars([DATA['top_p_0.8']['0'],DATA['top_p_0.8']['1'],0],y=1.6);self.play(Transform(chart,new),run_time=.6);self.change([n2],text('Retain → renormalize → sample',37,ACC).move_to([0,-1.8,0]));self.finish()

class B10_Scene(Base):
 def construct(self):
    self.title('Where the Scores Come From')
    inp=VGroup(text('Input',36).move_to([-4.4,1.8,0]),*[box(t,2.25,.8,36).move_to([x,1.8,0]) for x,t in zip([-1.9,.8,3.5],['START','I','drink'])]);target=VGroup(text('Target',36).move_to([-4.4,.5,0]),*[box(t,2.25,.8,36).move_to([x,.5,0]) for x,t in zip([-1.9,.8,3.5],['I','drink','tea'])]);self.reveal(inp,target)
    self.cue('Cross-entropy');loss=box('Target probability → loss',7,.85,38).move_to([0,-1.05,0]);self.reveal(loss)
    self.cue('Backpropagation');update=box('Gradients update parameters',7,.85,38).move_to([0,-2.4,0]);update_arrow=arrow(loss.get_bottom(),update.get_top(),ACC);self.reveal(update,update_arrow)
    self.cue('A causal mask');self.play(FadeOut(loss),FadeOut(update),FadeOut(update_arrow),run_time=.25)
    cells=VGroup(*[box('allow' if j<=i else 'block',2.25,.56,34).move_to([x,-.65-i*.72,0]) for i in range(3) for j,x in enumerate([-1.9,.8,3.5])]);row_labels=VGroup(*[text(t,34).move_to([-4.4,-.65-i*.72,0]) for i,t in enumerate(['START →','I →','drink →'])]);self.reveal(cells,row_labels);self.note('Mask: query rows → input-key columns',y=-3.1);self.finish()

class B11_Scene(Base):
 def construct(self):
    self.title('A Greedy Choice Can Lose')
    root=box('Start',2,.7,36).move_to([0,2,0]);a=box('A · 0.6',3,.8).move_to([-3.5,.7,0]);b=box('B · 0.4',3,.8).move_to([3.5,.7,0]);self.reveal(root,a,b,arrow(root.get_left(),a.get_top(),ACC),arrow(root.get_right(),b.get_top(),PALE))
    self.cue('Greedy takes');left=VGroup(text('X: 0.51     Y: 0.49',36),text('AX = 0.306',42,ACC)).arrange(DOWN,buff=.5).move_to([-3.5,-1,0]);self.reveal(left,arrow(a.get_bottom(),left.get_top(),ACC))
    self.cue('But B');right=VGroup(text('X: 0.99     Y: 0.01',36),text('BX = 0.396',42,ACC)).arrange(DOWN,buff=.5).move_to([3.5,-1,0]);self.reveal(right,arrow(b.get_bottom(),right.get_top(),ACC));self.note('Constructed tree · every second token ends with EOS');self.finish()

class B12_Scene(Base):
 def construct(self):
    self.title('How Generation Stops')
    loop=box('Generation loop',5).move_to([0,1.7,0]);self.reveal(loop)
    nodes=VGroup(*[box(s,3.4,1.1,36) for s in ['EOS token','Stop condition','Token limit']]).arrange(RIGHT,buff=.6).move_to([0,-.1,0])
    self.cue('end-of-sequence');self.reveal(nodes[0],arrow(loop.get_bottom(),nodes[0].get_top(),ACC))
    self.cue('configured');self.reveal(nodes[1],arrow(loop.get_bottom(),nodes[1].get_top(),ACC))
    self.cue('token limit');self.reveal(nodes[2],arrow(loop.get_bottom(),nodes[2].get_top(),ACC))
    self.cue('decodes');out=box('Generated IDs → readable text',9).move_to([0,-2,0]);self.reveal(out);self.finish()

class B13_Scene(Base):
 def construct(self):
    self.title('Test the Decoder')
    rows=VGroup(*[box(s,10.8,.85,37) for s in ['PASS    Probabilities sum to 1','PASS    Lower T increases leader mass','PASS    Top-p excludes juice; sum stays 1','PASS    Greedy AX ≠ maximum-probability BX']]).arrange(DOWN,buff=.35).move_to([0,.15,0])
    self.cue('sum');self.reveal(rows[0]);self.cue('Lower');self.reveal(rows[1]);self.cue('Top-p');self.reveal(rows[2]);self.cue('Finally');self.reveal(rows[3]);self.note('Recorded Python checks · constructed toy decoder');self.finish()
