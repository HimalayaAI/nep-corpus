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
TEAL = '#087F8C'
GOLD = '#0B1D3A'
CORAL = '#C84655'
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
            rect=RoundedRectangle(width=2.35,height=2.75,corner_radius=.12,stroke_color=color,stroke_width=2,fill_color=WHITE,fill_opacity=.6)
            fold=Line([.66,1.34,0],[1.02,1.0,0],color=color,stroke_width=2)
            lines=VGroup(*[Line(LEFT*.72,RIGHT*(.72 if i%3 else .48),stroke_color=MUTED,stroke_opacity=.52) for i in range(6)]).arrange(DOWN,buff=.21)
            lines.move_to([0,-.05,0])
            t=label(name,21,color).next_to(rect,UP,buff=.15)
            return VGroup(rect,fold,lines,t).move_to([x,0,0])
        en=document('Government English',BLUE,-4.55)
        ne=document('सरकारी नेपाली',GOLD,-1.25)
        self.play(DrawBorderThenFill(en),DrawBorderThenFill(ne),run_time=1.1)
        fingerprint=VGroup(label('source bytes',18,MUTED),label('SHA-256',22,BLUE),label('edition · page',18,MUTED)).arrange(DOWN,buff=.1).move_to([-4.55,-2.65,0])
        self.play(LaggedStart(*[FadeIn(x,shift=UP*.1) for x in fingerprint],lag_ratio=.14),run_time=.9)
        self.play(Indicate(en[2][0],color=BLUE),Indicate(ne[2][0],color=GOLD),run_time=.7)
        extraction=label('OCR / extraction',18,MUTED).move_to([-1.25,-1.8,0])
        quarantine=VGroup(SurroundingRectangle(extraction,color=CORAL,buff=.12),label('QUARANTINED',17,CORAL).next_to(extraction,DOWN,buff=.22))
        self.play(Transform(ne[2],VGroup(*[Line(LEFT*.48,RIGHT*.48,color=CORAL,stroke_width=2).move_to(l) for l in ne[2]])),FadeIn(extraction),run_time=.8)
        self.play(Create(quarantine[0]),FadeIn(quarantine[1]),run_time=.65)
        boundary=DashedLine([.75,-2.15,0],[.75,1.15,0],color=GOLD,stroke_width=2)
        self.play(Create(boundary))
        model=RoundedRectangle(width=2.25,height=1.65,corner_radius=.14,stroke_color=TEAL,stroke_width=2).move_to([2.65,.0,0])
        mt=VGroup(label('explicit model',23,TEAL),label('proposition',17,MUTED)).arrange(DOWN,buff=.12).move_to(model)
        proof=RoundedRectangle(width=2.15,height=1.65,corner_radius=.14,stroke_color=BLUE,stroke_width=2).move_to([5.35,.0,0])
        pt=VGroup(label('Lean kernel',23,BLUE),label('proof checked',17,MUTED)).arrange(DOWN,buff=.12).move_to(proof)
        a1=Arrow([.95,0,0],[1.45,0,0],buff=.02,color=MUTED)
        a2=Arrow([3.8,0,0],[4.25,0,0],buff=.02,color=MUTED)
        self.play(GrowArrow(a1),Create(model),FadeIn(mt),run_time=.9)
        self.play(GrowArrow(a2),Create(proof),FadeIn(pt),run_time=.9)
        self.play(Indicate(proof,color=BLUE,scale_factor=1.08),run_time=.6)
        self.note('A proof checks a proposition. Legal fidelity needs source review.',GOLD)
        self.finish()

class ProhibitionExample(Chapter):
    chapter=3
    def construct(self):
        self.begin('From Article 16 to a Lean proof', 'Article 16(2)  ·  pilot model of a single prohibition')
        source=RoundedRectangle(width=11.0,height=.92,corner_radius=.12,stroke_color=BLUE,stroke_width=2,fill_color=WHITE,fill_opacity=.52).move_to(UP*1.38)
        quote=label('“No law shall be made providing for the death penalty to anyone.”',25,INK).move_to(source)
        cite=label('Article 16(2)',17,BLUE).next_to(source,LEFT,buff=.24)
        self.play(Create(source),Write(quote),FadeIn(cite),run_time=1.5)
        code=RoundedRectangle(width=5.35,height=2.15,corner_radius=.16,stroke_color=BLUE,stroke_width=2,fill_color=WHITE,fill_opacity=.65).move_to(LEFT*2.75+DOWN*.55)
        code_title=label('MODEL · one prohibition',17,MUTED).next_to(code,UP,buff=.13)
        defn=VGroup(label('def Permitted (b : Bool) : Prop :=',19,INK),label('  b = false',28,BLUE)).arrange(DOWN,aligned_edge=LEFT,buff=.18).move_to(code)
        self.play(DrawBorderThenFill(code),FadeIn(code_title),Write(defn),run_time=1.6)
        assumption=RoundedRectangle(width=3.45,height=.78,corner_radius=.13,stroke_color=GOLD,fill_color=WHITE,fill_opacity=.7).move_to(RIGHT*3.05+UP*.25)
        assume_text=label('proposal: b = true',22,GOLD).move_to(assumption)
        self.play(Create(assumption),FadeIn(assume_text),run_time=.8)
        arrow=Arrow([-0.05,.2,0],[1.1,.2,0],buff=.08,color=MUTED)
        self.play(GrowArrow(arrow))
        substitution=VGroup(label('substitute b := true',17,MUTED),label('true = false',37,CORAL)).arrange(DOWN,buff=.18).move_to([3.0,-.8,0])
        self.play(FadeIn(substitution[0],shift=DOWN*.1),TransformFromCopy(defn[1],substitution[1]),run_time=1.0)
        contradiction=Cross(substitution[1],stroke_color=CORAL,stroke_width=4,scale_factor=1.15)
        self.play(Create(contradiction),run_time=.65)
        verdict=VGroup(Circle(radius=.28,color=TEAL,stroke_width=3),label('theorem rejects this input',20,TEAL)).arrange(RIGHT,buff=.18).move_to(DOWN*2.22)
        self.play(FadeIn(verdict[0],scale=.4),Write(verdict[1]),run_time=.9)
        self.note('Lean checks this implication. A reader supplies the premise.')
        self.finish()

class FlagWitness(Chapter):
    chapter=4
    def construct(self):
        self.begin('Where do you draw the flag?', 'Article 8(2) · government English edition · PDF page 4')
        excerpt=RoundedRectangle(width=10.6,height=1.0,corner_radius=.12,stroke_color=BLUE,stroke_width=2,fill_color=WHITE,fill_opacity=.55).move_to(UP*1.3)
        source=label('“as provided for in Schedule-1”',31,INK).move_to(excerpt)
        cite=label('Article 8(2)',17,BLUE).next_to(excerpt,LEFT,buff=.16)
        self.play(Create(excerpt),Write(source),FadeIn(cite),run_time=1.25)
        article=Circle(radius=.48,color=BLUE,stroke_width=3).move_to(LEFT*4.15+DOWN*.6)
        at=label('Art. 8',20,BLUE).move_to(article)
        schedule1=RoundedRectangle(width=2.25,height=1.0,corner_radius=.12,stroke_color=TEAL,stroke_width=3).move_to(RIGHT*1.2+DOWN*.3)
        s1=label('Schedule 1',22,TEAL).move_to(schedule1)
        schedule2=RoundedRectangle(width=2.25,height=1.0,corner_radius=.12,stroke_color=MUTED,stroke_width=2).move_to(RIGHT*4.55+DOWN*.3)
        s2=label('Schedule 2',22,MUTED).move_to(schedule2)
        self.play(Create(article),FadeIn(at),Create(schedule1),FadeIn(s1),Create(schedule2),FadeIn(s2),run_time=1.1)
        edge=CurvedArrow(article.get_right()+UP*.13,schedule1.get_left()+UP*.22,angle=-.3,color=TEAL,stroke_width=4)
        self.play(Create(edge),Indicate(source,color=TEAL),run_time=.9)
        chosen=label('recorded edge',17,TEAL).move_to([-.8,-1.05,0])
        self.play(FadeIn(chosen))
        wrong=CurvedArrow(article.get_right()+DOWN*.13,schedule2.get_left()+DOWN*.22,angle=.25,color=CORAL,stroke_width=3)
        self.play(Create(wrong),run_time=.7)
        wrong_mark=Cross(wrong,stroke_color=CORAL,stroke_width=4)
        self.play(Create(wrong_mark),FadeOut(chosen),run_time=.65)
        self.play(FadeOut(wrong),FadeOut(wrong_mark),run_time=.35)
        rejected=label('not the cited destination',17,CORAL).next_to(schedule2,DOWN,buff=.16)
        self.play(FadeIn(rejected,shift=UP*.08),run_time=.4)
        verdict=label('source says Schedule 1',22,TEAL).move_to(DOWN*1.6)
        self.play(Write(verdict),run_time=.8)
        self.note('Both schedules exist. Checking the recorded edge distinguishes them.')
        self.finish()

class TwoHouses(Chapter):
    chapter=5
    def construct(self):
        self.begin('Two Houses. Two denominators.','Constitutional capacity is not necessarily current membership')
        left=grid(275,25,.19,radius=.048).move_to([-3.2,.15,0])
        for i,d in enumerate(left): d.set_color(BLUE if i<165 else GOLD)
        right=grid(59,10,.29,radius=.065).move_to([3.8,.15,0])
        for i,d in enumerate(right): d.set_color(TEAL if i<56 else GOLD)
        lt=label('House of Representatives',25).move_to([-3.2,1.48,0])
        rt=label('National Assembly',25).move_to([3.8,1.48,0])
        self.play(FadeIn(lt,shift=DOWN*.15),FadeIn(rt,shift=DOWN*.15))
        self.play(LaggedStart(*[FadeIn(d,scale=.25) for d in left[:165]],lag_ratio=.002),run_time=1.8)
        self.play(LaggedStart(*[FadeIn(d,scale=.25) for d in left[165:]],lag_ratio=.003),run_time=1.2)
        self.play(LaggedStart(*[FadeIn(d,scale=.35) for d in right[:56]],lag_ratio=.012),run_time=1.5)
        self.play(LaggedStart(*[FadeIn(d,scale=.35) for d in right[56:]],lag_ratio=.08),run_time=.65)
        le=equation('165 + 110 = 275',38).move_to([-3.2,-1.65,0])
        re=equation('56 + 3 = 59',38).move_to([3.8,-1.65,0])
        self.play(Write(le),Write(re),run_time=1.3)
        self.play(Indicate(left[:165],color=BLUE),Indicate(left[165:],color=GOLD),Indicate(right[:56],color=TEAL),Indicate(right[56:],color=GOLD),run_time=1.0)
        self.play(FadeIn(label('165 constituency + 110 proportional · Art. 84(1)',17,MUTED).next_to(le,DOWN)),FadeIn(label('56 elected + 3 nominated · Art. 86(2)',17,MUTED).next_to(re,DOWN)),run_time=.8)
        self.note('Seat totals are checked; representation rules are outside this pilot.')
        self.finish()

class Threshold(Chapter):
    chapter=6
    def construct(self):
        self.begin('Where does the last vote land?','Article 274(8) · pilot reading: apply the threshold separately to each House')
        eq=equation('a / n ≥ 2 / 3',56).move_to(UP*.95)
        self.play(Write(eq),run_time=1.5)
        self.play(Transform(eq,equation('3a ≥ 2n',56).move_to(eq)),run_time=1.5)
        vars=label('a = yes votes      n = then members',21,MUTED).move_to(UP*.2)
        self.play(FadeIn(vars))
        # One track per House; the marker crosses the exact integer boundary.
        track1=NumberLine(x_range=[181,186,1],length=7.5,include_numbers=False,color=MUTED).move_to(LEFT*1.65+DOWN*.72)
        ticks1=VGroup(*[label(str(n),16,MUTED).next_to(track1.n2p(n),DOWN,buff=.12) for n in range(181,187)])
        row1=label('HoR · n = 275',18,INK).next_to(track1,UP,buff=.2).align_to(track1,LEFT)
        self.play(Create(track1),FadeIn(ticks1),FadeIn(row1),run_time=1.0)
        dot1=Dot(track1.n2p(183),color=CORAL,radius=.13)
        fail1=label('183  fails',20,CORAL).next_to(dot1,UP,buff=.2)
        self.play(FadeIn(dot1),FadeIn(fail1),run_time=.6)
        self.play(dot1.animate.move_to(track1.n2p(184)).set_color(TEAL),Transform(fail1,label('184  passes',20,TEAL).next_to(track1.n2p(184),UP,buff=.2)),run_time=1.2)
        track2=NumberLine(x_range=[37,42,1],length=8,include_numbers=False,color=MUTED).move_to(DOWN*1.9)
        ticks2=VGroup(*[label(str(n),16,MUTED).next_to(track2.n2p(n),DOWN,buff=.12) for n in range(37,43)])
        row2=label('NA · n = 59',18,INK).next_to(track2,UP,buff=.2).align_to(track2,LEFT)
        self.play(Create(track2),FadeIn(ticks2),FadeIn(row2),run_time=1.0)
        dot2=Dot(track2.n2p(39),color=CORAL,radius=.13)
        fail2=label('39  fails',20,CORAL).next_to(dot2,UP,buff=.2)
        self.play(FadeIn(dot2),FadeIn(fail2),run_time=.55)
        self.play(dot2.animate.move_to(track2.n2p(40)).set_color(TEAL),Transform(fail2,label('40  passes',20,TEAL).next_to(track2.n2p(40),UP,buff=.2)),run_time=1.1)
        note=label('one House cannot make up for the other',18,MUTED).move_to(DOWN*2.73)
        self.play(FadeIn(note,shift=UP*.1))
        self.note('Changing current membership changes the threshold. Example: 180 / 270 passes.')
        self.finish()

class ProofBoundary(Chapter):
    chapter=7
    def construct(self):
        self.begin('Make the checker earn trust','Successful proofs, rejected mutations, and an explicit trust boundary')
        stats=VGroup(label(str(verified_data()['theorem_count']),60,TEAL),label('THEOREMS CHECKED',18,MUTED),
            label(str(verified_data()['negative_checks_rejected']),58,CORAL),label('INVALID CLAIMS REJECTED',18,MUTED)).arrange(DOWN,buff=.12).move_to(LEFT*4.2+DOWN*.3)
        self.play(FadeIn(stats,shift=UP*.15),run_time=.8)
        checker=RoundedRectangle(width=2.5,height=2.3,corner_radius=.18,stroke_color=BLUE,stroke_width=3,fill_color=WHITE,fill_opacity=.65).move_to(RIGHT*.05+DOWN*.15)
        gears=VGroup(Circle(radius=.42,color=BLUE,stroke_width=3),label('Lean',24,BLUE)).arrange(DOWN,buff=.08).move_to(checker)
        self.play(Create(checker),FadeIn(gears,scale=.8),run_time=.8)
        claims=VGroup(label('Article 309 exists',23,INK),label('60 votes / 59 members',23,INK),label('165 + 110 = 274',23,INK)).arrange(DOWN,aligned_edge=LEFT,buff=.42).move_to(RIGHT*4.15+UP*.35)
        self.play(LaggedStart(*[FadeIn(m,shift=LEFT*.18) for m in claims],lag_ratio=.25),run_time=1.4)
        for claim in claims:
            arrow=Arrow(claim.get_left(),checker.get_right(),buff=.14,color=CORAL,stroke_width=2)
            self.play(GrowArrow(arrow),run_time=.35)
            self.play(Indicate(checker,color=CORAL),run_time=.4)
            self.play(Create(Cross(claim,stroke_color=CORAL,stroke_width=3,scale_factor=1.05)),run_time=.35)
            self.play(FadeOut(arrow),run_time=.2)
        audit=VGroup(label('kernel',19,TEAL),label('axiom audit',19,TEAL),label('source hashes',19,TEAL)).arrange(RIGHT,buff=.25).move_to([.4,-1.55,0])
        self.play(LaggedStart(*[FadeIn(m,shift=UP*.1) for m in audit],lag_ratio=.2),run_time=.7)
        self.note('Voting is one condition. Provincial consent, timing and authentication remain separate.',GOLD)
        self.finish()

class StructuralRelease(Chapter):
    chapter=8
    def construct(self):
        counts=json.loads((ROOT/'output/structural-summary.json').read_text())
        self.begin('What can we train on?', 'English edition · article membership and citation completion')
        train_count=counts['train']; eval_count=counts['heldout']
        train=label(f"{train_count} training facts",33,BLUE).move_to(LEFT*2.55+UP*1.48)
        evaluation=label(f"{eval_count} held-out facts",33,INK).move_to(RIGHT*2.45+UP*1.48)
        self.play(Write(train),FadeIn(evaluation,shift=UP*.12),run_time=1.0)
        max_width=4.6
        train_bar=RoundedRectangle(width=max_width,height=.62,corner_radius=.12,stroke_color=BLUE,stroke_width=2,fill_color=WHITE,fill_opacity=.55).move_to(LEFT*2.8+UP*.62)
        eval_bar=RoundedRectangle(width=max_width,height=.62,corner_radius=.12,stroke_color=INK,stroke_width=2,fill_color=WHITE,fill_opacity=.55).move_to(RIGHT*2.8+UP*.62)
        self.play(Create(train_bar),Create(eval_bar),run_time=.7)
        t_struct=Rectangle(width=max_width*(counts['train_articles']/train_count),height=.56,stroke_width=0,fill_color=BLUE,fill_opacity=.85).align_to(train_bar,LEFT).move_to(train_bar.get_left()+RIGHT*(max_width*(counts['train_articles']/train_count)/2))
        t_refs=Rectangle(width=max_width*((train_count-counts['train_articles'])/train_count),height=.56,stroke_width=0,fill_color=TEAL,fill_opacity=.9).next_to(t_struct,RIGHT,buff=0)
        e_struct=Rectangle(width=max_width*(counts['heldout_articles']/eval_count),height=.56,stroke_width=0,fill_color=BLUE,fill_opacity=.85).align_to(eval_bar,LEFT).move_to(eval_bar.get_left()+RIGHT*(max_width*(counts['heldout_articles']/eval_count)/2))
        e_refs=Rectangle(width=max_width*((eval_count-counts['heldout_articles'])/eval_count),height=.56,stroke_width=0,fill_color=TEAL,fill_opacity=.9).next_to(e_struct,RIGHT,buff=0)
        self.play(GrowFromEdge(t_struct,LEFT),GrowFromEdge(t_refs,LEFT),GrowFromEdge(e_struct,LEFT),GrowFromEdge(e_refs,LEFT),run_time=1.5)
        key=VGroup(Dot(color=BLUE),label('article → part',18,MUTED),Dot(color=TEAL),label('restore citation',18,MUTED)).arrange(RIGHT,buff=.15).move_to(DOWN*.18)
        self.play(FadeIn(key),run_time=.55)
        counts_row=VGroup(label(f"{counts['train_articles']} articles",20,BLUE),label(f"{train_count-counts['train_articles']} citations",20,TEAL),
                           label(f"{counts['heldout_articles']} articles",20,BLUE),label(f"{eval_count-counts['heldout_articles']} citations",20,TEAL)).arrange(RIGHT,buff=.4).move_to(DOWN*.9)
        self.play(LaggedStart(*[FadeIn(m,shift=UP*.12) for m in counts_row],lag_ratio=.14),run_time=1.0)
        split=label('Whole source articles stay in one split',21,INK).move_to(DOWN*1.7)
        self.play(Write(split),run_time=.7)
        self.note('7 legal annotations pending independent review · 0 approved legal interpretations')
        self.finish()
