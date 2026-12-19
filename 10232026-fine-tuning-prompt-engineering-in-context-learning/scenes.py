"""Native teaching figures. Adaptation calculations derive from evidence/results.json."""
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

class B02_Scene(Base):
 def construct(self):
    self.title('Two Places to Change Behavior')
    top=chain(['Prompt context','Fixed model','Response'],1.1,3.35)
    self.reveal(label('INFERENCE: instructions + examples',(0,2.2),36),top[0][0])
    self.cue('top lane');self.reveal(top[0][1:],top[1]);pulse(self,top[0][0].get_right(),top[0][1].get_left())
    self.cue('bottom lane');bottom=chain(['Training data','Loss + optimizer','Saved parameters'],-1.2,3.35)
    self.reveal(label('DURING TRAINING',(0,-.15),36),bottom)
    pulse(self,bottom[0][0].get_right(),bottom[0][2].get_left())
    self.cue('categories overlap');self.note('Examples in context are also a prompt-design choice');self.finish()

class B03_Scene(Base):
 def construct(self):
    self.title('One Task, One Answer Key')
    rules=VGroup(box('Money issues → BILLING',5.5,1,38),box('Sign-in issues → ACCESS',5.5,1,38)).arrange(RIGHT,buff=.5).move_to([0,1.7,0])
    self.reveal(rules[0]);self.cue('Sign-in');self.reveal(rules[1])
    self.cue('ticket says');ticket=box('I was charged twice.',7,1.15,48).move_to([0,-.05,0]);self.reveal(ticket)
    self.cue('expected label');answer=box('BILLING',4,1,48).move_to([0,-1.85,0]);answer[1].set_color(ACC);self.reveal(answer,arrow(ticket.get_bottom(),answer.get_top(),ACC))
    self.cue('answer key');self.note('Constructed policy · expected answer, not model output',-3.05);self.finish()

class B04_Scene(Base):
 def construct(self):
    self.title('Prompt Engineering: State the Rule')
    a=panel(['Classify the ticket as BILLING or ACCESS.'],11,40,padding=.3).move_to([0,1.9,0]);self.reveal(a)
    self.cue('Define');b=panel(['Money issues are BILLING.','Sign-in issues are ACCESS.'],11,38,padding=.3).move_to([0,.3,0]);self.reveal(b)
    self.cue('exactly one label');c=panel(['Return exactly one label.','Ticket: I was charged twice.    Label: ?'],11,38,padding=.3).move_to([0,-1.6,0]);self.reveal(c)
    self.cue('zero-shot');self.note('Zero demonstrations · trained parameters unchanged',-3.05);self.finish()

class B05_Scene(Base):
 def construct(self):
    self.title('In-Context Learning: Show the Pattern')
    self.reveal(label('Same label policy. Return exactly one label.',(0,2.15),34))
    pairs=VGroup(panel(['I need a refund.','Label: BILLING'],5.4,40),panel(['I cannot sign in.','Label: ACCESS'],5.4,40)).arrange(RIGHT,buff=.6).move_to([0,.75,0])
    self.cue('refund');self.reveal(pairs[0]);self.cue('cannot sign in');self.reveal(pairs[1])
    self.cue('intended pattern');query=panel(['Ticket: I was charged twice.','Label: ?'],8,42).move_to([0,-1.35,0]);self.reveal(query)
    self.cue('prompt engineering');self.note('Two demonstrations · same fixed model',-3.05);self.finish()

class B06_Scene(Base):
 def construct(self):
    self.title('What Learning Means Here')
    model=box('Trained parameters: fixed',5,1,40).move_to([2.8,1.4,0]);context=box('Examples + query',5,1,40).move_to([-3,1.4,0]);link=arrow(context.get_right(),model.get_left(),ACC)
    self.reveal(context,model,link)
    self.cue('activations');cells=VGroup(*[Square(side_length=.5,stroke_color=PALE,fill_color=INK,fill_opacity=.55) for _ in range(6)]).arrange(RIGHT,buff=.22).move_to([2.8,-.25,0]);self.reveal(cells,label('Activations respond',(2.8,-1.15),34))
    pulse(self,context.get_right(),model.get_left());self.play(cells[1].animate.set_fill(ACC,opacity=1),cells[4].animate.set_fill(ACC,opacity=1),run_time=.5)
    self.cue('Remove the examples');new=box('Query only',5,1,40).move_to(context);self.play(Transform(context,new),run_time=.5);self.play(cells[1].animate.set_fill(INK,opacity=.55),cells[2].animate.set_fill(ACC,opacity=1),run_time=.5)
    self.cue('storage is separate');self.note('Resending stored examples is not a training update');self.finish()

class B07_Scene(Base):
 def construct(self):
    self.title('Fine-Tuning: Train on Examples')
    flow=chain(['Labeled examples','Predictions + targets','Loss'],1.35,3.35);self.reveal(flow[0][0]);self.cue('target responses');self.reveal(flow[0][1],flow[1][0]);self.cue('loss');self.reveal(flow[0][2],flow[1][1])
    lower=chain(['Optimizer','Updated parameters','Saved checkpoint'],-1.1,3.35)
    self.cue('optimizer');self.reveal(lower[0][0],lower[0][1],lower[1][0]);self.reveal(arrow([5.55,.8,0],[5.55,.15,0],ACC),arrow([5.55,.15,0],[-4.0,.15,0],ACC),arrow([-4.0,.15,0],lower[0][0].get_top(),ACC))
    pulse(self,lower[0][0].get_right(),lower[0][1].get_left())
    self.cue('Save the result');self.reveal(lower[0][2],lower[1][1]);self.note('Training updates persist in the saved parameters');self.finish()

class B08_Scene(Base):
 def construct(self):
    self.title('One Update You Can Calculate')
    self.reveal(label('Toy binary classifier · not an LLM',(0,2.25),32))
    formula1=formula(r'p=\frac{1}{1+\exp(-wx)}',1.1,4.0);self.reveal(formula1,label('Input x = 1     Target y = 1',(0,.1),36))
    self.cue('weight starts');before=VGroup(box('Weight 0.4000',4.7,1,40),box(f'Probability {DATA["probability_before"]:.4f}',4.7,1,40)).arrange(RIGHT,buff=.7).move_to([0,-1.2,0]);self.reveal(before)
    self.cue('One gradient step');self.change([formula1],formula(r'w_{\mathrm{new}}=w-\eta(p-y)x',1.1,6.4));self.reveal(label('Learning rate η = 0.5 · gradient −0.4013',(0,-2.45),32))
    after=VGroup(box(f'Weight {DATA["weight_after"]:.4f}',4.7,1,40),box(f'Probability {DATA["probability_after"]:.4f}',4.7,1,40)).arrange(RIGHT,buff=.7).move_to(before)
    self.play(Transform(before,after),run_time=.65)
    self.cue('loss on this example');self.note(f'Example loss: {DATA["loss_before"]:.4f} → {DATA["loss_after"]:.4f}',-3.15);self.finish()

class B09_Scene(Base):
 def construct(self):
    self.title('Fine-Tuning Can Train an Adapter')
    base=box('Base weights: frozen',5,1.05,42).move_to([1,1.3,0]);adapter=box('LoRA update: trainable',5,1.05,40).move_to([1,-.65,0]);inp=box('Input',2,1,40).move_to([-4.5,.3,0]);out=box('Combined\noutput',2.5,1.2,36).move_to([5,.3,0]);self.reveal(inp,base)
    self.cue('LoRA');self.reveal(adapter);self.reveal(arrow(inp.get_top(),base.get_left(),INK),arrow(inp.get_bottom(),adapter.get_left(),ACC))
    self.cue('together');self.reveal(out,arrow(base.get_right(),out.get_top(),INK),arrow(adapter.get_right(),out.get_bottom(),ACC))
    self.cue('parameters were optimized');self.note('Frozen base + trained adapter = adapted model');self.finish()

class B10_Scene(Base):
 def construct(self):
    self.title('Combine the Methods')
    inputs=VGroup(*[box(s,4.7,.85,36) for s in ['Task instructions','Optional examples','New ticket']]).arrange(DOWN,buff=.45).move_to([-3.3,.1,0]);model=box('Fine-tuned model',4.5,1.15,42).move_to([3,.1,0])
    self.reveal(model);self.cue('prompt');self.reveal(inputs[0]);self.cue('include examples');self.reveal(inputs[1]);self.reveal(inputs[2])
    arrows=VGroup(*[arrow(n.get_right(),[model.get_left()[0],.1+offset,0],ACC) for n,offset in zip(inputs,[.38,0,-.38])]);self.reveal(arrows);pulse(self,inputs[2].get_right(),model.get_left())
    self.cue('training change persists');self.note('Saved adaptation + request-specific context');self.finish()

class B11_Scene(Base):
 def construct(self):
    self.title('A Conflicting Demonstration')
    left=panel(['WRITTEN RULE','Money issues → BILLING'],5.5,38).move_to([-3,1.15,0]);right=panel(['DEMONSTRATION','Refund → ACCESS'],5.5,38).move_to([3,1.15,0]);self.reveal(left)
    self.cue('one demonstration');self.reveal(right);right[1][1].set_color(ACC)
    self.cue('conflicting signals');warning=box('Conflict test · outcome unknown',9,1,42).move_to([0,-.65,0]);self.reveal(warning)
    self.cue('example order');self.change([warning],box('A → B     versus     B → A',9,1,44).move_to([0,-.65,0]))
    self.cue('correctness');self.note('Check correctness · coverage · order sensitivity');self.finish()

class B12_Scene(Base):
 def construct(self):
    self.title('Compare on Unseen Tickets')
    splits=VGroup(*[box(s,3.5,.9,36) for s in ['Training pool','Development set','Held-out test']]).arrange(RIGHT,buff=.5).move_to([0,1.95,0]);self.reveal(splits[0]);self.cue('development data');self.reveal(splits[1]);self.cue('held-out test');self.reveal(splits[2])
    self.cue('Measure');heads=['Method','Accuracy','Format','Latency','Tokens'];xs=[-4.5,-1.4,.7,2.8,4.8]
    headers=VGroup(*[label(s,(x,.65),32) for s,x in zip(heads,xs)]);self.reveal(headers)
    for y,name in zip([-.25,-1.1,-1.95],['Instruction-only','Few-shot','Fine-tuned']):
     row=VGroup(label(name,(-4.5,y),34),*[label('Measure',(x,y),30,MUTED) for x in xs[1:]])
     self.reveal(row)
    self.cue('decoding settings');self.note('Same test cases · documented settings · no invented scores',-3.05);self.finish()

class B13_Scene(Base):
 def construct(self):
    self.title('Choose Based on the Failure')
    rows=[]
    for y,a,b in [(1.65,'Unclear task','Improve instructions'),(.05,'Pattern needs examples','Test few-shot prompting'),(-1.55,'Recurring gap + quality data','Evaluate fine-tuning')]:
     left=box(a,5.1,1,36).move_to([-3.1,y,0]);right=box(b,5.1,1,36).move_to([3.1,y,0]);rows.append(VGroup(left,right,arrow(left.get_right(),right.get_left(),ACC)))
    self.cue('underspecified');self.reveal(rows[0]);self.cue('examples communicate');self.reveal(rows[1]);self.cue('recurring task');self.reveal(rows[2])
    self.cue('no universal');self.note('Choose by held-out quality and operating requirements',-3.05);self.finish()
