"""Original mathematical explainer, rendered with Manim Community. No LaTeX required."""
from manim import *
import json
from pathlib import Path
import os
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
LOGO_PATH = ROOT/'social/assets/hal-primary-lockup.png'
def verified_data():
    return json.loads((ROOT/'output/demo-data.json').read_text())
AUDIO_DIR = Path(os.environ.get('CONSTITUTION_DEMO_AUDIO_DIR', ROOT/'demo/audio'))
TIMING = json.loads((AUDIO_DIR/'timing.json').read_text())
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
        self.add_sound(str(AUDIO_DIR/f'{self.__class__.__name__}.wav'))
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
        article_refs=[r for r in refs if r['target_kind']=='article']
        edges=VGroup(*[Line(nodes[int(r['source'].split('.')[-1])-1],nodes[r['target']-1],stroke_color=BLUE,stroke_opacity=.24,stroke_width=1) for r in article_refs])
        self.play(LaggedStart(*[Create(e) for e in edges],lag_ratio=.012),run_time=2.8)
        if len(edges): self.play(Indicate(edges[0],color=TEAL,scale_factor=1.15),run_time=.75)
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

class StructuralFact(Chapter):
    chapter=3
    def construct(self):
        self.begin('A source fact becomes a theorem','Article 84 · Part 8 · structural membership only')
        article=RoundedRectangle(width=4.25,height=1.2,corner_radius=.14,stroke_color=BLUE,stroke_width=3,fill_color=WHITE,fill_opacity=.7).move_to(LEFT*3.1+UP*.5)
        atext=VGroup(label('ARTICLE 84',18,BLUE),label('Composition of House',21,INK),label('of Representatives',21,INK)).arrange(DOWN,buff=.05).move_to(article)
        part=RoundedRectangle(width=3.9,height=1.2,corner_radius=.14,stroke_color=TEAL,stroke_width=3,fill_color=WHITE,fill_opacity=.7).move_to(RIGHT*3.1+UP*.5)
        ptext=VGroup(label('PART 8',18,TEAL),label('Federal Legislature',22,INK)).arrange(DOWN,buff=.09).move_to(part)
        self.play(Create(article),FadeIn(atext,shift=UP*.12),run_time=.8)
        arrow=Arrow(article.get_right(),part.get_left(),color=BLUE,stroke_width=3)
        self.play(GrowArrow(arrow),Create(part),FadeIn(ptext,shift=UP*.12),run_time=1.1)
        lean=RoundedRectangle(width=10.2,height=1.0,corner_radius=.12,stroke_color=MUTED,stroke_width=1.5,fill_color=WHITE,fill_opacity=.72).move_to(DOWN*.85)
        code=label('article_84_is_in_part_8',27,INK,'Menlo').move_to(lean)
        self.play(Create(lean),Write(code),run_time=.9)
        check=VGroup(Circle(radius=.25,color=TEAL,stroke_width=3),label('✓',16,TEAL))
        proof=VGroup(check,label('Lean kernel checks the recorded membership',21,TEAL)).arrange(RIGHT,buff=.18).move_to(DOWN*1.85)
        self.play(FadeIn(proof[0],scale=.5),Write(proof[1]),run_time=.8)
        self.play(Indicate(article,color=BLUE),Indicate(part,color=TEAL),run_time=.7)
        self.note('A checked structure fact; it makes no claim about legal meaning.')
        self.finish()

class FlagWitness(Chapter):
    chapter=4
    def construct(self):
        bilingual=os.environ.get('CONSTITUTION_DEMO_BILINGUAL')=='1'
        sub='Article 8(2) · government editions · English p. 4 / Nepali p. 3' if bilingual else 'Article 8(2) · government English edition · PDF page 4'
        self.begin('Where do you draw the flag?', sub)
        excerpt=RoundedRectangle(width=10.6,height=1.25 if bilingual else 1.0,corner_radius=.12,stroke_color=BLUE,stroke_width=2,fill_color=WHITE,fill_opacity=.55).move_to(UP*1.0)
        if bilingual:
            source=VGroup(label('The method of drawing out the flag and other particulars',21,INK),
                          label('relating thereto shall be as provided for in Schedule-1.',21,INK)).arrange(DOWN,buff=.04).move_to(excerpt)
            lang=label('ENGLISH EDITION',14,BLUE).move_to(excerpt.get_left()+RIGHT*.86+UP*.43)
        else:
            source=label('“as provided for in Schedule-1”',31,INK).move_to(excerpt)
            lang=None
        cite=label('Article 8(2)',17,BLUE).next_to(excerpt,LEFT,buff=.16)
        self.play(Create(excerpt),Write(source),FadeIn(cite),run_time=1.25)
        if bilingual: self.play(FadeIn(lang),run_time=.3)
        article=Circle(radius=.48,color=BLUE,stroke_width=3).move_to(LEFT*4.15+DOWN*.95)
        at=label('Art. 8',20,BLUE).move_to(article)
        schedule1=RoundedRectangle(width=2.25,height=1.0,corner_radius=.12,stroke_color=TEAL,stroke_width=3).move_to(RIGHT*1.2+DOWN*.75)
        s1=label('Schedule 1',22,TEAL).move_to(schedule1)
        schedule2=RoundedRectangle(width=2.25,height=1.0,corner_radius=.12,stroke_color=MUTED,stroke_width=2).move_to(RIGHT*4.55+DOWN*.75)
        s2=label('Schedule 2',22,MUTED).move_to(schedule2)
        self.play(Create(article),FadeIn(at),Create(schedule1),FadeIn(s1),Create(schedule2),FadeIn(s2),run_time=1.1)
        edge=CurvedArrow(article.get_right()+UP*.13,schedule1.get_left()+UP*.22,angle=-.3,color=TEAL,stroke_width=4)
        self.play(Create(edge),Indicate(source,color=TEAL),run_time=.9)
        chosen=label('recorded edge',17,TEAL).move_to([-.8,-1.58,0])
        self.play(FadeIn(chosen),run_time=.35)
        if bilingual:
            self.play(Indicate(source,color=BLUE),run_time=.7)
            self.wait(5, frozen_frame=False)
            self.play(Indicate(edge,color=TEAL),run_time=.7)
            self.wait(2, frozen_frame=False)
            nepali_source=VGroup(label('नेपालको राष्ट्रिय झण्डा, राष्ट्रिय झण्डा बनाउने तरीका',21,INK),
                                 label('र तत्सम्बन्धी अन्य विवरण अनुसूची–१ मा उल्लेख भए बमोजिम हुनेछ ।',21,INK)).arrange(DOWN,buff=.04).move_to(excerpt)
            nepali_lang=label('नेपाली संस्करण',14,BLUE).move_to(lang)
            self.play(Transform(source,nepali_source),Transform(lang,nepali_lang),run_time=1.0)
            self.play(Indicate(source,color=TEAL),Indicate(edge,color=TEAL),run_time=.8)
            self.wait(4, frozen_frame=False)
        else:
            self.wait(9, frozen_frame=False)
        wrong=CurvedArrow(article.get_right()+DOWN*.13,schedule2.get_left()+DOWN*.22,angle=.25,color=CORAL,stroke_width=3)
        self.play(Create(wrong),run_time=.7)
        wrong_mark=Cross(wrong,stroke_color=CORAL,stroke_width=4)
        self.play(Create(wrong_mark),FadeOut(chosen),run_time=.65)
        self.play(FadeOut(wrong),FadeOut(wrong_mark),run_time=.35)
        rejected=label('not the cited destination',17,CORAL).next_to(schedule2,DOWN,buff=.16)
        self.play(FadeIn(rejected,shift=UP*.08),run_time=.4)
        verdict=label('source says Schedule 1',22,TEAL).move_to(DOWN*1.6)
        self.play(Write(verdict),run_time=.8)
        if os.environ.get('CONSTITUTION_DEMO_FLAG_BUILD','1')=='1':
            # Animate the opening construction from Schedule 1 using the same
            # normalized coordinates represented in FlagGeometry.lean.
            self.wait(1.5, frozen_frame=False)
            self.play(*[FadeOut(m) for m in [excerpt,source,lang,cite,article,at,schedule1,s1,schedule2,s2,edge,chosen,wrong,wrong_mark,rejected,verdict] if m is not None],run_time=.6)
            title=label('Schedule 1 · build the opening geometry',24,INK).move_to(UP*1.48)
            proof=label('Lean checked: AC ⟂ AB   ·   AC = 4/3 AB',21,TEAL).move_to(DOWN*2.25)
            boundary=label('Official Schedule 1 image shown · full construction is not yet formalized',15,MUTED).move_to(DOWN*2.72)
            self.play(FadeIn(title),FadeIn(proof),FadeIn(boundary),run_time=.6)
            scale=2.05
            A=np.array([-2.8,-1.75,0]); B=A+np.array([scale,0,0]); C=A+np.array([0,scale*4/3,0]); D=A+np.array([0,scale,0])
            E=B+(D-B)/np.linalg.norm(D-B)*scale
            F=np.array([A[0],E[1],0]); G=F+np.array([scale,0,0])
            # The diagram reveals each source instruction in sequence.
            ab=Line(A,B,color=BLUE,stroke_width=5); ac=Line(A,C,color=TEAL,stroke_width=5)
            a_lbl=label('A',18,INK).next_to(A,DL,buff=.1); b_lbl=label('B',18,INK).next_to(B,DR,buff=.1)
            c_lbl=label('C',18,INK).next_to(C,UL,buff=.1); d_lbl=label('D',18,INK).next_to(D,LEFT,buff=.1)
            self.play(Create(ab),FadeIn(a_lbl),FadeIn(b_lbl),run_time=1.0)
            self.play(Create(ac),FadeIn(c_lbl),run_time=1.0)
            angle=RightAngle(ab,ac,length=.22,color=TEAL)
            self.play(Create(angle),run_time=.4)
            self.wait(1.0, frozen_frame=False)
            d_dot=Dot(D,color=GOLD)
            self.play(FadeIn(d_dot,scale=.5),run_time=.35)
            self.play(FadeIn(d_lbl),run_time=.3)
            bd=Line(B,D,color=BLUE,stroke_width=4)
            self.play(Create(bd),run_time=.8)
            self.wait(.8, frozen_frame=False)
            e_dot=Dot(E,color=GOLD,radius=.07); e_lbl=label('E',18,INK).next_to(E,RIGHT,buff=.1)
            self.play(MoveAlongPath(e_dot,Line(B,E)),FadeIn(e_lbl),run_time=1.0)
            fg=Line(F,G,color=TEAL,stroke_width=4); cg=Line(C,G,color=TEAL,stroke_width=4)
            self.play(Create(fg),Create(cg),run_time=1.1)
            self.wait(1.0, frozen_frame=False)
            # Draw the Schedule-derived outline, then reveal the exact
            # government illustration for details outside this Lean model.
            pennant=Polygon(A,B,E,G,C,color=BLUE,stroke_width=4,fill_color='#DC143C',fill_opacity=0)
            self.play(Create(pennant),run_time=.8)
            self.play(*[FadeOut(m) for m in [ab,ac,bd,fg,cg,angle,a_lbl,b_lbl,c_lbl,d_lbl,d_dot,e_lbl,e_dot]],run_time=.65)
            self.play(pennant.animate.set_fill('#DC143C',opacity=.92),run_time=.7)
            source_flag=ImageMobject(str(ROOT/'demo/assets/nepal-flag-schedule1.png')).set_height(2.8).move_to(DOWN*.15)
            source_label=label('Government English edition · Schedule 1, p. 185',14,MUTED).next_to(source_flag,DOWN,buff=.08)
            self.play(FadeOut(pennant),FadeIn(source_flag,shift=UP*.15),FadeIn(source_label),run_time=1.0)
            self.play(Indicate(proof,color=TEAL),run_time=.8)
        note='Schedule 1 construction shown · the stated Lean properties are proved' if bilingual else 'Both schedules exist. Checking the recorded edge distinguishes them.'
        self.note(note)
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

class FlagRatio(Chapter):
    chapter=6
    def construct(self):
        self.begin('Why is AC four-thirds of AB?','Schedule 1 · normalized construction · item (2)')
        A=np.array([-1.25,-1.8,0]); B=A+RIGHT*2.4; C=A+UP*3.2; D=A+UP*2.4
        ab=Line(A,B,color=BLUE,stroke_width=5); ac=Line(A,C,color=TEAL,stroke_width=5)
        self.play(Create(ab),run_time=1.0)
        self.play(Create(ac),run_time=1.1)
        angle=RightAngle(ab,ac,length=.22,color=TEAL)
        self.play(Create(angle),run_time=.45)
        d_dot=Dot(D,color=GOLD); d_label=label('D',18,INK).next_to(D,LEFT,buff=.1)
        self.play(FadeIn(d_dot,scale=.5),FadeIn(d_label),run_time=.5)
        a_label=label('A',18,INK).next_to(A,DL,buff=.1)
        b_label=label('B',18,INK).next_to(B,DR,buff=.1)
        c_label=label('C',18,INK).next_to(C,UL,buff=.1)
        self.play(FadeIn(a_label),FadeIn(b_label),FadeIn(c_label),run_time=.45)
        ab_mark=DoubleArrow(A+DOWN*.28,B+DOWN*.28,color=BLUE,stroke_width=2,buff=0)
        ad_mark=DoubleArrow(A+LEFT*.34,D+LEFT*.34,color=GOLD,stroke_width=2,buff=0)
        dc_mark=DoubleArrow(D+RIGHT*.42,C+RIGHT*.42,color=CORAL,stroke_width=2,buff=0)
        self.play(GrowArrow(ab_mark),GrowArrow(ad_mark),GrowArrow(dc_mark),run_time=1.0)
        self.play(FadeIn(label('AB',19,BLUE).next_to(ab_mark,DOWN,buff=.08)),
                  FadeIn(label('AD = AB',17,GOLD).next_to(ad_mark,LEFT,buff=.12)),
                  FadeIn(label('DC = AB / 3',17,CORAL).next_to(dc_mark,RIGHT,buff=.12)),run_time=.8)
        self.play(Indicate(dc_mark,color=CORAL),run_time=.6)
        equation_obj=equation('AC = AB + AB / 3 = 4 / 3 AB',34,INK).move_to(DOWN*2.82)
        self.play(Write(equation_obj),run_time=1.2)
        theorem=label('Lean theorem: flag_height_is_four_thirds_base',18,TEAL,'Menlo').move_to(DOWN*3.25)
        self.play(FadeIn(theorem),Indicate(angle,color=TEAL),run_time=.9)
        limit=label('Proved in normalized coordinates · remaining construction details are open',15,MUTED).move_to(DOWN*3.68)
        self.play(FadeIn(limit),run_time=.45)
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
        claims=VGroup(label('Article 309 exists',23,INK),label('308 articles = 307',23,INK),label('165 + 110 = 274',23,INK)).arrange(DOWN,aligned_edge=LEFT,buff=.42).move_to(RIGHT*4.15+UP*.35)
        self.play(LaggedStart(*[FadeIn(m,shift=LEFT*.18) for m in claims],lag_ratio=.25),run_time=1.4)
        for claim in claims:
            arrow=Arrow(claim.get_left(),checker.get_right(),buff=.14,color=CORAL,stroke_width=2)
            self.play(GrowArrow(arrow),run_time=.35)
            self.play(Indicate(checker,color=CORAL),run_time=.4)
            self.play(Create(Cross(claim,stroke_color=CORAL,stroke_width=3,scale_factor=1.05)),run_time=.35)
            self.play(FadeOut(arrow),run_time=.2)
        audit=VGroup(label('kernel',19,TEAL),label('axiom audit',19,TEAL),label('source hashes',19,TEAL)).arrange(RIGHT,buff=.25).move_to([.4,-1.55,0])
        self.play(LaggedStart(*[FadeIn(m,shift=UP*.1) for m in audit],lag_ratio=.2),run_time=.7)
        self.note('Structural and arithmetic checks do not settle legal meaning.',GOLD)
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
