"""Original mathematical explainer, rendered with Manim Community. No LaTeX required."""
from manim import *
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
LOGO_PATH = ROOT/'social/assets/hal-primary-lockup.png'
def verified_data():
    return json.loads((ROOT/'output/demo-data.json').read_text())
TIMING = json.loads((ROOT/'demo/audio/timing.json').read_text())
BG = '#FFFFFF'
INK = '#0B1D3A'
MUTED = '#405873'
BLUE = '#106EFD'
TEAL = '#106EFD'
GOLD = '#0B1D3A'
CORAL = '#106EFD'
config.background_color = BG
config.frame_rate = 30

def sky_gradient():
    """Airy white-to-blue brand field; keep all foreground elements high contrast."""
    h, w = 810, 1440
    white = np.array([255, 255, 255], dtype=float)
    cyan = np.array([227, 248, 252], dtype=float)
    blue = np.array([207, 227, 255], dtype=float)
    x = np.linspace(0, 1, w)[None, :, None]
    y = np.linspace(0, 1, h)[:, None, None]
    t = (x + y) / 2
    a = np.minimum(t * 2, 1)
    b = np.maximum((t - .5) * 2, 0)
    pixels = white[None, None, :] * (1-a) + cyan[None, None, :] * a
    pixels = pixels * (1-b) + blue[None, None, :] * b
    return pixels.astype(np.uint8)


def label(s, size=28, color=INK, font='Arial'):
    return Text(s, font=font, font_size=size, color=color)

def equation(s, size=48, color=INK):
    return label(s,size,color,'Arial')

def grid(n, cols, spacing=.2, color=BLUE, radius=.055):
    return VGroup(*[Dot(radius=radius,color=color).move_to(np.array([(i%cols)*spacing,-(i//cols)*spacing,0])) for i in range(n)]).move_to(ORIGIN)

class Chapter(Scene):
    chapter=0
    def begin(self,title,sub):
        self.start=self.time
        self.add_sound(str(ROOT/f'demo/audio/{self.__class__.__name__}.wav'))
        sky=ImageMobject(sky_gradient()).stretch_to_fit_width(config.frame_width).stretch_to_fit_height(config.frame_height).set_z_index(-100)
        self.add(sky)
        logo=ImageMobject(str(LOGO_PATH)).set_width(1.0).to_corner(UL,buff=.34)
        number=label(f'{self.chapter:02d} / 08',16,BLUE).to_corner(UR,buff=.42)
        titleobj=label(title,38).move_to(UP*2.62)
        subobj=label(sub,20,MUTED).move_to(UP*1.98)
        self.chrome=Group(logo,number,titleobj,subobj)
        self.play(FadeIn(self.chrome),run_time=.7)
    def note(self,text,color=MUTED):
        self.footer=label(text,20,color).move_to(DOWN*3.24)
        self.play(FadeIn(self.footer,shift=UP*.12),run_time=.5)
    def finish(self):
        remaining=TIMING[self.__class__.__name__]- (self.time-self.start)+.7
        if remaining>0: self.wait(remaining)
        self.play(*[FadeOut(m) for m in list(self.mobjects)],run_time=.6)

class ConstitutionMap(Chapter):
    chapter=1
    def construct(self):
        self.begin('A constitution becomes a map','नेपालको संविधान  ·  a versioned structural foundation')
        nodes=grid(verified_data()['article_count'],22,.31,radius=.045).move_to(LEFT*1.6+DOWN*.35)
        targets=[d.get_center().copy() for d in nodes]
        for i,d in enumerate(nodes):
            t=i*2*np.pi/len(nodes)
            d.move_to(np.array([-1.6+2.3*np.cos(t),-.35+2.3*np.sin(t),0]))
            d.set_color([BLUE,TEAL,GOLD][i%3])
        self.play(LaggedStart(*[FadeIn(d,scale=.2) for d in nodes],lag_ratio=.003),run_time=1.5)
        self.play(*[d.animate.move_to(p) for d,p in zip(nodes,targets)],run_time=2.3)
        nums=VGroup(label(str(verified_data()['article_count']),68,BLUE),label('ARTICLES',19,MUTED),
            label(str(verified_data()['part_count']),54,TEAL),label('PARTS',19,MUTED),
            label(str(verified_data()['schedule_heading_count']),54,GOLD),label('SCHEDULE HEADINGS',17,MUTED)).arrange(DOWN,buff=.12).move_to(RIGHT*4.2+DOWN*.3)
        self.play(FadeIn(nums,shift=LEFT*.3))
        refs=[json.loads(s) for s in (ROOT/'data/reference-candidates.jsonl').read_text().splitlines()]
        edges=VGroup(*[Line(nodes[int(r['source'].split('.')[-1])-1],nodes[r['target']-1],stroke_color=BLUE,stroke_opacity=.24,stroke_width=1) for r in refs if r['target_kind']=='article'])
        self.play(Create(edges),run_time=2)
        self.note(f"{verified_data()['reference_candidates']} explicit reference candidates · existence checked, meaning unreviewed")
        self.play(Indicate(nodes[273],color=GOLD,scale_factor=4),run_time=1.5)
        self.finish()

class EvidenceToModel(Chapter):
    chapter=2
    def construct(self):
        self.begin('The source is not the model','Keep every transformation visible')
        def document(name,color,x):
            rect=Rectangle(width=2.4,height=2.8,stroke_color=color,stroke_width=2)
            lines=VGroup(*[Line(LEFT*.85,RIGHT*(.85 if i%3 else .5),stroke_color=MUTED,stroke_opacity=.6) for i in range(6)]).arrange(DOWN,buff=.21)
            t=label(name,22,color).next_to(rect,UP,buff=.18)
            return VGroup(rect,lines,t).move_to([x,.0,0])
        en=document('English source',BLUE,-4.7)
        ne=document('नेपाली स्रोत',GOLD,-1.65)
        self.play(DrawBorderThenFill(en),DrawBorderThenFill(ne),run_time=1.5)
        hashes=label('SHA-256 + edition + page',20,MUTED).move_to([-3.2,-1.9,0])
        quarantine=label('TEXT EXTRACTION\nQUARANTINED',19,CORAL).move_to([-1.65,-.15,0])
        self.play(FadeIn(hashes),FadeOut(ne[1]),FadeIn(quarantine))
        model=Circle(radius=.85,stroke_color=TEAL).move_to([2,.0,0])
        mt=label('explicit\nmodel',27,TEAL).move_to(model)
        proof=Circle(radius=.85,stroke_color=BLUE).move_to([4.8,.0,0])
        pt=label('checked\nproof',27,BLUE).move_to(proof)
        a1=Arrow([-.1,0,0],[1.05,0,0],buff=.05,color=MUTED)
        a2=Arrow([2.9,0,0],[3.9,0,0],buff=.05,color=MUTED)
        self.play(GrowArrow(a1),Create(model),FadeIn(mt),run_time=1.2)
        self.play(GrowArrow(a2),Create(proof),FadeIn(pt),run_time=1.2)
        boundary=DashedLine([.55,-2.3,0],[.55,1.35,0],color=GOLD,stroke_width=2)
        self.play(Create(boundary))
        self.note('A proof checks a proposition. Legal fidelity needs source review.',GOLD)
        self.finish()

class BilingualEvidence(Chapter):
    chapter=3
    def construct(self):
        self.begin('Pair the texts. Keep review visible.','One provision · separate source witnesses · alignment pending')
        left=RoundedRectangle(width=5.55,height=3.15,corner_radius=.08,stroke_color=BLUE,stroke_width=2).move_to(LEFT*3.08+UP*.22)
        right=RoundedRectangle(width=5.55,height=3.15,corner_radius=.08,stroke_color=GOLD,stroke_width=2).move_to(RIGHT*3.08+UP*.22)
        lhead=label('ENGLISH CONSOLIDATION',18,BLUE).move_to(left.get_top()+DOWN*.31)
        rhead=label('मूल नेपाली पाठ',22,GOLD).move_to(right.get_top()+DOWN*.31)
        en=label('Any law inconsistent with this\nConstitution shall, to the extent of\nsuch inconsistency, be void.',23,INK).move_to(left).scale(.88)
        ne=label('यस संविधानसँग बाझिने कानून\nबाझिएको हदसम्म अमान्य हुनेछ ।',26,INK).move_to(right).scale(.9)
        self.play(Create(left),Create(right),FadeIn(lhead),FadeIn(rhead),run_time=1.2)
        self.play(Write(en),Write(ne),run_time=2.4)
        ep=label('Government English PDF · page 3',17,MUTED).next_to(left,DOWN,buff=.16)
        np=label('Government Nepali PDF · page image 2',17,MUTED).next_to(right,DOWN,buff=.16)
        self.play(FadeIn(ep),FadeIn(np),run_time=.8)
        status=label('3 quote pairs in pilot  ·  independent review pending',22,GOLD).move_to(DOWN*2.35)
        self.play(FadeIn(status,shift=UP*.12),run_time=.8)
        self.note('A paired record is evidence for review, not a certified translation.',GOLD)
        self.finish()

class TwoHouses(Chapter):
    chapter=4
    def construct(self):
        self.begin('Two Houses. Two denominators.','Constitutional capacity is not necessarily current membership')
        left=grid(275,25,.19,radius=.048).move_to([-3.2,.15,0])
        for i,d in enumerate(left): d.set_color(BLUE if i<165 else GOLD)
        right=grid(59,10,.29,radius=.065).move_to([3.8,.15,0])
        for i,d in enumerate(right): d.set_color(TEAL if i<56 else CORAL)
        lt=label('House of Representatives',25).move_to([-3.2,1.48,0])
        rt=label('National Assembly',25).move_to([3.8,1.48,0])
        self.play(FadeIn(lt),FadeIn(rt))
        self.play(LaggedStart(*[FadeIn(d,scale=.3) for d in left],lag_ratio=.002),run_time=2)
        self.play(LaggedStart(*[FadeIn(d,scale=.3) for d in right],lag_ratio=.01),run_time=1.5)
        le=equation('165 + 110 = 275',38).move_to([-3.2,-1.65,0])
        re=equation('56 + 3 = 59',38).move_to([3.8,-1.65,0])
        self.play(Write(le),Write(re),run_time=2)
        self.play(FadeIn(label('Article 84(1)',19,MUTED).next_to(le,DOWN)),FadeIn(label('Article 86(2)',19,MUTED).next_to(re,DOWN)))
        self.note('Seat totals are checked; representation rules are outside this pilot.')
        self.finish()

class Threshold(Chapter):
    chapter=5
    def construct(self):
        self.begin('Where does the last vote land?','Article 274(8) · pilot reading: apply the threshold separately to each House')
        eq=equation('a / n ≥ 2 / 3',56).move_to(UP*.95)
        self.play(Write(eq),run_time=1.5)
        self.play(Transform(eq,equation('3a ≥ 2n',56).move_to(eq)),run_time=1.5)
        vars=label('a = yes votes      n = then members',21,MUTED).move_to(UP*.2)
        self.play(FadeIn(vars))
        line=NumberLine(x_range=[180,186,1],length=8,include_numbers=False,color=MUTED).move_to(DOWN*.75)
        labels=VGroup(*[label(str(n),20,MUTED).next_to(line.n2p(n),DOWN,buff=.18) for n in range(180,187)])
        self.play(Create(line),FadeIn(labels))
        dot=Dot(line.n2p(183),color=CORAL,radius=.11)
        fail=label('183: one vote short',25,CORAL).move_to([-2,-1.8,0])
        self.play(FadeIn(dot),FadeIn(fail))
        self.wait(.5)
        self.play(dot.animate.move_to(line.n2p(184)).set_color(TEAL),Transform(fail,label('184: minimum at n = 275',25,TEAL).move_to([0,-1.8,0])),run_time=1.4)
        small=label('National Assembly: 39 fails → 40 passes at n = 59',23,BLUE).move_to(DOWN*2.45)
        self.play(FadeIn(small))
        self.note('Changing current membership changes the threshold. Example: 180 / 270 passes.')
        self.finish()

class PoolingTrap(Chapter):
    chapter=6
    def construct(self):
        self.begin('A tempting shortcut fails','A counterexample to pooling votes across the two Houses')
        l=equation('200 / 275',44,BLUE).move_to([-3.4,.9,0])
        r=equation('23 / 59',44,CORAL).move_to([3.4,.9,0])
        self.play(Write(l),Write(r))
        self.play(FadeIn(label('House of Representatives',20,MUTED).next_to(l,UP)),FadeIn(label('National Assembly',20,MUTED).next_to(r,UP)))
        arrows=VGroup(Arrow([-3,.35,0],[-.8,-.5,0],color=MUTED),Arrow([3,.35,0],[.8,-.5,0],color=MUTED))
        self.play(*[GrowArrow(a) for a in arrows])
        pooled=equation('223 / 334 ≥ 2 / 3',44,TEAL).move_to(DOWN*.9)
        self.play(Write(pooled),run_time=1.5)
        self.play(FadeIn(label('POOLED TEST: PASS',20,TEAL).next_to(pooled,DOWN)))
        self.wait(.5)
        ring=SurroundingRectangle(r,color=CORAL,buff=.2,corner_radius=.08)
        self.play(Create(ring),Indicate(r,color=CORAL))
        rejected=label('23 < 40   →   PER-HOUSE TEST: FAIL',28,CORAL).move_to(DOWN*2.4)
        self.play(FadeIn(rejected,shift=UP*.2))
        self.note('This exposes a modeling mistake, not a constitutional defect.',GOLD)
        self.finish()

class ProofBoundary(Chapter):
    chapter=7
    def construct(self):
        self.begin('Make the checker earn trust','Successful proofs, rejected mutations, and an explicit trust boundary')
        stats=VGroup(label(str(verified_data()['theorem_count']),64,TEAL),label('THEOREMS CHECKED',20,MUTED),
            label(str(verified_data()['negative_checks_rejected']),64,CORAL),label('INVALID CLAIMS REJECTED',20,MUTED)).arrange(DOWN,buff=.14).move_to(LEFT*4.3+DOWN*.25)
        self.play(FadeIn(stats))
        claims=VGroup(label('Article 309 exists',27,CORAL),label('60 yes votes from 59 members',27,CORAL),label('165 + 110 = 274',27,CORAL)).arrange(DOWN,aligned_edge=LEFT,buff=.48).move_to([1.7,.5,0])
        self.play(LaggedStart(*[FadeIn(m,shift=RIGHT*.2) for m in claims],lag_ratio=.3),run_time=2)
        marks=VGroup(*[Cross(m,stroke_color=CORAL,stroke_width=2,scale_factor=1.05) for m in claims])
        self.play(LaggedStart(*[Create(m) for m in marks],lag_ratio=.3),run_time=1.5)
        audit=label('Kernel proof + axiom audit + source hashes',24,TEAL).move_to([1.3,-1.55,0])
        self.play(FadeIn(audit))
        self.note('Voting is one condition. Provincial consent, timing and authentication remain separate.',GOLD)
        self.finish()

class CorpusGate(Chapter):
    chapter=8
    def construct(self):
        self.begin('A proof becomes a traceable example','Source → interpretation → theorem → review → training')
        names=['Quotation','Model','Proof','Review','Training']
        colors=[BLUE,GOLD,TEAL,GOLD,MUTED]
        nodes=VGroup()
        for i,(name,col) in enumerate(zip(names,colors)):
            c=Circle(radius=.62,color=col,stroke_width=2).move_to([(i-2)*2.55,.65,0])
            t=label(name,22,col).next_to(c,DOWN,buff=.24)
            num=label(str(i+1),32,col).move_to(c)
            nodes.add(VGroup(c,t,num))
        self.play(LaggedStart(*[FadeIn(n,scale=.85) for n in nodes],lag_ratio=.2),run_time=2)
        arrows=VGroup(*[Arrow(nodes[i][0].get_right(),nodes[i+1][0].get_left(),buff=.15,color=MUTED) for i in range(4)])
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows],lag_ratio=.3),run_time=1.8)
        gate=Line([4,-.2,0],[4,1.5,0],color=GOLD,stroke_width=5)
        self.play(Create(gate))
        stats=label(f"{verified_data()['research_records']} research examples     ·     {verified_data()['approved_training_records']} approved for training",32,INK).move_to(DOWN*1.5)
        self.play(FadeIn(stats))
        sub=label('Bilingual alignment + legal review + recorded evidence',23,GOLD).move_to(DOWN*2.15)
        self.play(FadeIn(sub))
        self.note('Complete structural index. Partial semantic pilot. A reproducible foundation.',TEAL)
        self.finish()
