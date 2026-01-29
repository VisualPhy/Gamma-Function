from manim import*
from manim_voiceover import VoiceoverScene
from manim_voiceover.services.gtts import GTTSService
import random as r
import math as m

def myt(text):
            return Text(text, font="LMRoman9")
def myta(t):
    return AnimationGroup(*[FadeIn(i) for i in t], lag_ratio=0.1)

def fact(n):
            if n==0:
                return 1
            
            prod = 1
            for i in range(1,n+1):
                prod*=i
            return prod

script = ["suppose... there are five people standing in a row", #1
        "in how many different ways can we arrange these people", #1
        "the obvious answer is five factorial that is 120, which we've all learned in high school math",#2
        "but what if I ask you, how many ways to arrange one and a half people",#3
        "this seems weird at first glance, but...",#4
        "but why to bother about such question at the very first place?",#5
        "whats the motivation behind this?",#6
        "if we are anyway going to investigate this scene",#7
        "we would essentially be talking about fractional factorials",#8
        "probably negative and complex as well...",#9
        "the main reason is Interpolation", #10
        "for instance, a to the power m simple means multiplying a by itself m times",#11
        "but this breaks when we talk about non integer m, like 1/2",#12
        "the other reason is Generalisation",#13
        "suppose you want to find sum of natural numbers upto n",#14
        "one way is to manually keep adding",#15
        "the other hack is just to derive a formula and plug in n",#16
        "this method saves a lot of time in computing",#17
        "so why not do the same for factorials?",#18
        "instead of manually computing 100 factorial, it would be really easy to use a formula for it",#19
        "so our task is to find a formula for factorial", #20
        "this could be done in several ways", #21
        "the very first thought is to interpolate graphically",#22
        "i mean go on, just grab a pencil and plot some points and try to draw a smooth continuous line passing through them but the only problem here is that we end up realising that there are infinite ways to draw curve like this",#23
        "and thus, we can't be really sure which one is the right one",#24
        "the other one is expressing factorial as infinite series of product",#25
        "i mean this is very familiar to factorials itself", #26
        "surprisingly, around 1729, Euler himself tried this method", #27
        "this is a topic for some other video in the future",#28
        "first lets look at the third way, the integrals",#29
        "take a moment to digest this integral",#30
        "what we are gonna do now is simply differentiate both sides by t",#31
        "pause here and think that this is not something that we see everyday",#32
        "you may think that we can apply newton leibniz here, but apparently folks...",#33
        "this is not the case",#34
        "dt and dx here are not same. so newton leibniz fails",#35
        "but theres one more rule given by leibniz",#36
        "he says, if you still wanna take derivative,",#37
        "gently push it in and change it to partial dervative",#38
        "fine...lets proceed",#39
        "we are differentiating with respect to t, so x behaves like a constant here",#40
        "so we will just pull out the power and apply chain rule",#41
        "and we are keep differentiating this repeatedly to observe a very elegant pattern",#42
        "well, do you see something interesting here?...",#43
        "its Factorial !",#44
        "but o oh... we have to get rid of this thing",#45
        "well,simple, put t = 1",#45
        "and there we go. ",#46
        "how great achievement this is",#47
        "we converted something discrete into something completely continuous",#48
        "and if you put n -1 both sides",#49
        "you then basically derived a very special function"#50
        "the gamma function",#51
        "lets see some properties of this",#52
        "apply integration by parts here",#53
        "and after doing some hardcore math, we again arrive at yet another beautiful relation",#54
        "the recursion property",#55
        "this simply means that factorial of n is equal to the number itself multiplied by factorial of 1 less than it",#56
        "alright. lets comeback to the wierd question in the beginning, that is number of ways of arranging 1 and a half people",#57
        "can we find factorial of it?",#58
        "lets try...",#59
        "1 and a half is nothing but 3/2. ",#60
        "so using recursion property, 3/2 factorial is 3/2 times half factorial",#61
        "and in our gamma function, we put n=1/2. it gives gamma of 3/2 but essentially it is 1/2 factorial only",#62
        "now solving the integral, which ofcourse isnt a easy task",#63
        "but still, just take a look, and the method used, as it is not a regular integral, where regular tricks work",#64
        "and find that the half factorial is root pi /2",#65
        "so our 3/2 factorial becomes 3 root pi/4",#66
        "and ofcourse no doubt that gamma was the one who answered it..",#67
        "but wait... whats pi doing in the factorial?",#68
        "by now, you must have realised that all we doing are evaluating integrals which is nothing but finding the area under the curve",#69
        "so pi appearing here is not so shocking now. but still, finding where is the circle in it is an interesting task to do",#70
        "which i leave up to you..."#71
        ]
class s1(MovingCameraScene, VoiceoverScene):
    def construct(self):

        self.camera.background_color = "#292929"
        self.set_speech_service(GTTSService())

        
        # --- People SVGs ---
        i1 = SVGMobject("man_one_leg_cross")
        i2 = SVGMobject("man_one_leg_crossed_hand_spreaded")
        i3 = SVGMobject("man_hands__open")
        i4 = SVGMobject("man_hands_in_pocket")
        i5 = SVGMobject("man_waving")

        g = VGroup(i1, i2, i3, i4, i5)
        g.arrange(RIGHT, buff=1)
        g.move_to(ORIGIN)
        g.scale(0.7)

        # --- Labels ---
        l = VGroup(
            Text("A", font="LMRoman9").next_to(i1, DOWN, buff=0.3).scale(0.7),
            Text("B", font="LMRoman9").next_to(i2, DOWN, buff=0.3).scale(0.7),
            Text("C", font="LMRoman9").next_to(i3, DOWN, buff=0.3).scale(0.7),
            Text("D", font="LMRoman9").next_to(i4, DOWN, buff=0.3).scale(0.7),
            Text("E", font="LMRoman9").next_to(i5, DOWN, buff=0.3).scale(0.7),
        )

        lb = BraceLabel(
            g,
            text=r"5 \, \text{people}",
            brace_direction=UP,
            stroke_color=YELLOW,
            buff=0.1
        )

        g2 = VGroup(g, l)

        # --- Camera intro ---
        self.play(
            self.camera.frame.animate.move_to(i1).scale(0.3),
            run_time=0.01
        )


        with self.voiceover(text=script[0]) as tracker:
            self.play(
                DrawBorderThenFill(g, lag_ratio=0.4),
                self.camera.frame.animate.move_to(ORIGIN).scale(1 / 0.3),
                run_time=0.8
            )

            self.play(
                FadeIn(l, lag_ratio=0.4),
                Create(lb)
            )

        # --- Replacement pool ---
        r_group = [
            i1.copy(), i2.copy(), i3.copy(), i4.copy(), i5.copy(),
            i4.copy(), i1.copy(), i2.copy(), i3.copy(), i5.copy()
        ]

        # --- Creatures ---
        o1 = SVGMobject("lambda_creature_happy").to_corner(DL)
        o2 = (
            SVGMobject("bubble_speech")
            .next_to(o1, UP + RIGHT)
            .set_stroke(color=WHITE)
            .shift((DOWN + LEFT) * 0.4)
            .scale(1.5)
        )

        o3 = SVGMobject("PI_creature_happy").to_corner(DR).flip(DOWN)
        o4 = (
            SVGMobject("bubble_speech")
            .next_to(o3, UP + LEFT)
            .set_stroke(color=WHITE)
            .shift((DOWN + RIGHT) * 0.4)
            .scale(1.5)
            .flip(DOWN)
        )

        # --- Text ---
        t1 = (
            Text("how many ways to \narrange these 5 people?", font="LMRoman9")
            .scale(0.5)
            .move_to(o2.get_center())
            .shift((UP + RIGHT) * 0.4)
            .shift(LEFT * 0.4)
        )

        t2 = (
            Text("5!", font="LMRoman9")
            .scale(0.5)
            .move_to(o4.get_center())
            .shift((UP + RIGHT) * 0.4)
            .shift(LEFT * 0.4)
        )
        t3 = Text("I mean 5! = 120 ways", font="LMRoman9").move_to(t2).scale(0.5)
        update_grp = VGroup()
        # --- Animation loop ---
        for i in range(5):

            if i == 2:
                
                self.play(FadeOut(lb), run_time=0.3)
                o5 = SurroundingRectangle(g2,
                                          stroke_color="#6D5F2C",
                                           stroke_width=1).to_edge(UP)
                self.play(g2.animate.to_edge(UP),
                          Create(o5))
                with self.voiceover(text=script[1]) as tracker:
                    self.play(FadeIn(o1, shift=RIGHT), run_time=tracker.duration/3)
                    self.play(Create(o2), run_time=tracker.duration/3)
                    self.play(FadeIn(t1, lag_ratio=0.05), run_time=tracker.duration/3)

            if i == 4:
                with self.voiceover(text=script[2]) as tracker:
                    self.play(FadeIn(o3))
                    self.play(FadeIn(o4), run_time=0.3)
                    self.play(FadeIn(t2, lag_ratio=0.05), run_time=0.4)
                    self.wait(1)
                    self.play(ReplacementTransform(t2,t3), run_time=0.5)
            
            x = r.choice(g)
            y = r_group[i]
            update_grp.add(y)
            y.move_to(x)

            self.play(
                Transform(x, y),
                run_time=1
            )
        g3 = VGroup(i3,i4,i5)
        g4 = VGroup(l[3],l[2],l[4])

        t4 = MathTex(r"\text{cool... what about } \\ 1\frac{1}{2}\text{people} ?").move_to(t1).scale(0.5)
        with self.voiceover(text=script[3]) as tracker:
            self.play(FadeOut(g3, lag_ratio=0.1), i2.animate.set_opacity(0.5), FadeOut(g4), FadeOut(t1, lag_ratio=0.05), Write(t4))

        t5 = Text("what!?", font="LMRoman9").move_to(t3).scale(0.5)
        t6 = Text("Non sense...", font="LMRoman9").move_to(t5).scale(0.5)
        o6 = SVGMobject("PI_creature_terribly_awkward_and_confused").move_to(o3).flip(DOWN)

        with self.voiceover(text=script[4]) as tracker:
            self.play(FadeOut(o3),FadeIn(o6), ReplacementTransform(t3,t5))
            self.wait(0.5)
            self.play(ReplacementTransform(t5,t6))
        

        o7 = SVGMobject("gamma_creature_sassy").flip(DOWN).to_edge(DOWN).shift(RIGHT*8)
        
        self.play(o7.animate.shift(LEFT*6))
        

        o8 = (
        SVGMobject("bubble_speech")
        .next_to(o7, UP + LEFT)
        .set_stroke(color=WHITE)
        .shift((DOWN + RIGHT) * 0.4)
        .flip(DOWN)
            )
        
        t7 = MathTex(r"\frac{3\sqrt{\pi}}{4}").move_to(o8.get_center()).shift((UP + LEFT) * 0.4).shift(RIGHT * 0.4).scale(0.5)

        self.play(FadeIn(o8), FadeIn(t7, lag_ratio=0.05))
        self.wait(2)

        o9 = SVGMobject("PI_creature_angry").next_to(o7, LEFT, buff=6)
        

        o10 = (
        SVGMobject("bubble_speech")
        .next_to(o9, UP + RIGHT)
        .set_stroke(color=WHITE)
        .shift((DOWN + LEFT) * 0.4)
            )
        t8 = Text("HOW?", font="LMRoman9").move_to(o10.get_center()).shift((UP + LEFT) * 0.4).shift(RIGHT * 0.4).scale(0.5)
        t9 = Text("this ain't \nabout people..", font="LMRoman9").move_to(o8.get_center()).shift((UP + LEFT) * 0.4).shift(RIGHT * 0.4).scale(0.5)
        
        g5 = VGroup(o4,o2,t4,t6,t7)
        with self.voiceover(text=script[5]) as tracker:
            self.play(FadeOut(o1, shift=LEFT), AnimationGroup(FadeOut(o6, shift=LEFT), FadeIn(o9, shift=RIGHT), FadeOut(g5),lag_ratio=0.5))
            self.play(FadeIn(o10), Write(t8))
            self.play(Write(t9))

        o11 = SurroundingRectangle(Group(*self.mobjects), fill_color=BLACK, fill_opacity=1, stroke_color=TEAL).set_z_index(-1)
        cam_width = self.camera.frame_width
        cam_height = self.camera.frame_height
        self.play(self.camera.frame.animate.move_to([cam_width/2-0.2,-cam_height/2+0.2,0]).scale(2), FadeIn(o11))
        
        t10 = Text("Motivation ?", font="LMRoman9", color=YELLOW).scale(2).next_to(o11, RIGHT, buff=3.5)
        t11 = Text("*for fractional factorials", font="LMRoman9", color=TEAL_A).next_to(t10, DOWN, buff=1)
        t12 = Text("-ve factorials", font="LMRoman9", color=TEAL_B).next_to(t11, DOWN, buff=0.7)
        t13 = Text("complex factorials!", font="LMRoman9", color=TEAL_C).next_to(t12, DOWN, buff=0.7)
        
        with self.voiceover(text=script[6]) as tracker:
            self.play(AnimationGroup(
                        *[GrowFromCenter(i) for i in t10], 
                        lag_ratio=0.05)
                    )

        with self.voiceover(text=script[7]) as tracker:
            self.wait(tracker.duration)

        with self.voiceover(text=script[8]) as tracker:
            self.play(FadeIn(t11))

        with self.voiceover(text=script[9]) as tracker:
            self.play(AnimationGroup(FadeIn(t12), FadeIn(t13), lag_ratio=1))

        self.wait(1)


class s2(MovingCameraScene, VoiceoverScene):
    def construct(self):

        self.camera.background_color = "#292929"
        self.set_speech_service(GTTSService())

        

        t1 = myt("Interpolation").scale(1.7).to_corner(UL)

        t2 = MathTex(
            r"a^{m}",
            r"=",
            r"a \cdot a \cdot a \cdots",
            r"\text{ $m$ times}"
        )

        t2[0].set_color(BLUE)        # a^m
        t2[0][1].set_color(YELLOW)  # m (inside exponent)

        t2[2].set_color(BLUE)       # repeated a · a · a ...
             # (m times)
        o1 = Line([0,10,0], [0,-10,0], stroke_color=DARK_BROWN)


        with self.voiceover(text=script[10]) as tracker:
            self.play(Write(t1))
        
        with self.voiceover(text=script[11]) as tracker:
            self.play(myta(t2))
            self.wait(1)
            self.play(t2.animate.to_edge(LEFT), Create(o1))
        


        o2 = SurroundingRectangle(t2, stroke_width=2.5, stroke_color=BLUE_B, buff=0.3, stroke_opacity=0.7)
        o3 = Line(np.array(o2.get_center())+np.array(DOWN*2) + np.array(LEFT*0.5), o2.get_edge_center(DOWN)).add_tip(tip_length=0.3, tip_width=0.3)
        t3 = myt("Weak Definition").next_to(o3.get_start(), DOWN).scale(0.8)
        for i in range(4):
            t3[i].set_color(RED)


        with self.voiceover(text=script[12]) as tracker:
            self.play(Create(o2), FadeIn(o3), myta(t3))


        axes = NumberPlane(x_range=[-1,11,1],
                           y_range=[-10,30,1],
                           x_length=6,
                           y_length=20/2,
                           ).shift(RIGHT*self.camera.frame.width/4)
        axes.background_lines.set_stroke(opacity=0.2)
        axes.add_coordinates()

        curve = axes.plot(
            lambda x: 2**x,
            x_range=[0, 15],
            color=YELLOW,
            stroke_width=4
        )

        t4 = myt(" Strong Definition").to_corner(DR).scale(0.8)
        for i in range(6):
            t4[i].set_color(GREEN)
        t5 = MathTex(r"y = 2^{x}").to_corner(UR)
        dots = VGroup(Dot(axes.c2p(1,2,0)),Dot(axes.c2p(2,4,0)),Dot(axes.c2p(3,8,0)),Dot(axes.c2p(4,16,0)))

        self.play(Create(axes, lag_ratio=0.05), FadeIn(dots, lag_ratio=0.2), myta(t4))
        self.play(Create(curve), myta(t5))

        

        
        
        t1 = myt("Generalisation").scale(1.7).to_corner(UL)
        

        with self.voiceover(text=script[13]) as tracker:
            self.play(AnimationGroup(FadeOut(i) for i in self.mobjects))
            
            self.play(FadeIn(t1, shift=UP*5))

        t2 = MathTex(r"1+2+3+ \cdot \cdot \cdot n = ?").shift(UP*1.5)
        t3 = MathTex(r"\text{Sum = }", color=YELLOW).shift(LEFT*4+DOWN)
        g1 = VGroup(*[Integer(i) for i in range(1,11)])
        g1.arrange_in_grid(2, 5, buff=0.5)
        g1.next_to(t3, DOWN*3)
        o1 = Line(t2.get_edge_center(DOWN)+DOWN, t2.get_edge_center(DOWN)+5*DOWN, stroke_color=DARK_BROWN)
        v1 = ValueTracker(0)
        t4 = always_redraw(lambda: Integer(v1.get_value()).next_to(t3, RIGHT))
        t5 = MathTex(r"\text{Sum = }",r" \frac{n(n+1)}{2}").shift(RIGHT*4+DOWN)
        t6 = myt("Manual").next_to(t3, UP*3).set_color(TEAL_C)
        t7 = myt("Formula").next_to(t6, RIGHT*20).set_color(TEAL_B)
        t8 = MathTex(r"\frac{10(10+1)}{2}").move_to(t5[1])
        t9 = MathTex(r"\frac{10(11)}{2}").move_to(t5[1])
        t10 = MathTex(r"\frac{110}{2}").move_to(t5[1])
        t11 = MathTex(r"55").next_to(t5[0])

        for i in range(3):
            t5[0][i].set_color(YELLOW)
        sums = [i*(i+1)/2 for i in range(1,11)]


        with self.voiceover(text=script[14]) as tracker:
            self.play(Write(t2))
        
        with self.voiceover(text=script[15]) as tracker:
            self.play(myta(t6), FadeIn(t4), myta(t3))
            self.play(FadeIn(g1, lag_ratio=0.05))
            for i in range(len(g1)):
                self.play(g1[i].animate.move_to(t3).scale(0), run_time=0.2)
                self.play(v1.animate.set_value(sums[i]), run_time=0.1)

        with self.voiceover(text=script[16]) as tracker:
            self.play(myta(t7), Create(o1), myta(t5))
            self.wait(1)
            self.play(ReplacementTransform(t5[1], t8))
            self.play(ReplacementTransform(t8, t9))
            self.play(ReplacementTransform(t9, t10))
            self.play(ReplacementTransform(t10, t11))



        
        
        
        t12 = MathTex(r"n! = f(n)").shift(DOWN*3).scale(2)
        

        with self.voiceover(text=script[17]) as tracker:
            self.wait(tracker.duration)
        
        with self.voiceover(text=script[18]) as tracker:
            self.play(Write(t12))

        with self.voiceover(text=script[19]) as tracker:
            self.wait(tracker.duration)

        self.wait(1)


class s3(MovingCameraScene, VoiceoverScene):
    def construct(self):

        self.camera.background_color = "#292929"
        self.set_speech_service(GTTSService())

        black_box = Rectangle(width=self.camera.frame_width, height = self.camera.frame_height, fill_color=BLACK, fill_opacity=1, stroke_width=0).set_z_index(-2)

        t1 = MathTex(r"x! = f(x) \text{ }? ").scale(1.5).to_edge(UP)

        with self.voiceover(text=script[20]) as tracker:

            self.play(myta(t1))
        
        f1 = VGroup(*[Rectangle(height = self.camera.frame_height/3.2,width = self.camera.frame_width/3.2, fill_color=BLACK, fill_opacity=1, stroke_color=TEAL).set_z_index(-1) for _ in range(3)])
        f1.arrange(RIGHT)
        f1.to_edge(DOWN).shift(UP)
        
        axes = Axes(
            x_range=[-1, 11, 1],
            y_range=[-10, 300, 1],
            x_length=8,
            y_length=5,
            x_axis_config={"include_ticks": False},
            y_axis_config={"include_ticks": False},
        )
        k = ValueTracker(0.1)
        curve = always_redraw(lambda: axes.plot(
            lambda x: m.gamma(x + 1)*((1+k.get_value()*m.sin(PI*x))),
            x_range=[0, 5.2],  # keep small; factorial explodes fast
            color=YELLOW,
            stroke_width=4
        ))
        labels = VGroup(*[
            MathTex(f"{i}!").scale(0.4).next_to(
                axes.c2p(i, fact(i)), UP+LEFT, buff=0.15
                
            ).scale(2)
            for i in range(1, 8)
        ])
        dots = VGroup(*[Dot(axes.c2p(i,fact(i),0)) for i in range(0,6)])
        
        g = VGroup(axes, dots,curve)
        g.scale_to_fit_height(f1[0].height).scale_to_fit_width(f1[0].width).move_to(f1[0]).scale(0.8)
        d = Dot()

        g1 = VGroup(myt("Graphs !").next_to(f1[0], DOWN), myt("Euler...").next_to(f1[1], DOWN), myt("Integrals").next_to(f1[2], DOWN))
        g1.shift(UP*0.2)
        t2 = MathTex(r"(intuitive)!").next_to(g1[2], DOWN*0.4).scale(0.7)

        eq = MathTex(r"\left[\left(\frac{2}{1}\right)^{n}\frac{1}{1+n}\right]\left[\left(\frac{3}{2}\right)^{n}\frac{2}{2+n}\right]\left[\left(\frac{3}{4}\right)^{n}\frac{3}{3+n}\right] \cdot \cdot \cdot = n!")
        
        
        i1 = SVGMobject("euler7").scale(0.7).shift(DOWN*0.8)
        
        eq.move_to(f1[1]).scale(0.3).shift(DOWN*0.7)

        axes1 = Axes(
            x_range=[0, 3.5, 0.5],
            y_range=[0, 4, 0.5],
            x_length=7,
            y_length=5,
            axis_config={"color": BLUE},
        )
        axes1.center()
        
        # Function curve
        def func(x):
            return 0.5 * (x - 1)**2 + 1
        
        graph = axes1.plot(func, x_range=[0, 3], color=YELLOW)
        
        # Integration bounds
        a, b = 0.5, 2.5
        area = axes1.get_area(graph, x_range=[a, b], color=[BLUE_D, BLUE_A])
        
        # Labels on axes1
        x_label = MathTex("x").next_to(axes1.x_axis.get_end(), RIGHT)
        y_label = MathTex("y").next_to(axes1.y_axis.get_end(), UP)
        
        # Function label
        func_label = MathTex("f(x) = \\frac{1}{2}(x-1)^2 + 1").next_to(graph, UP, buff=0.2)
        
        # Integration bounds points
        a_dot = Dot(axes1.c2p(a, func(a)), color=RED)
        b_dot = Dot(axes1.c2p(b, func(b)), color=RED)
        a_label = MathTex("a").next_to(a_dot, DOWN)
        b_label = MathTex("b").next_to(b_dot, DOWN)
        
        # Riemann rectangles
        n_rects = 8
        rectangles = VGroup()
        dx = (b - a) / n_rects
        
        for i in range(n_rects):
            x_left = a + i * dx
            x_right = a + (i + 1) * dx
            x_mid = (x_left + x_right) / 2
            height = func(x_mid)
            
            rect = axes1.get_riemann_rectangles(
                graph,
                x_range=[x_left, x_right],
                dx=dx,
                stroke_width=1,
                stroke_color=WHITE,
                fill_opacity=0.5,
                color=(BLUE, GREEN)
            )
            rectangles.add(rect)
        
        # Integral equation
        integral_eq = MathTex(
            r"\int_a^b f(x)\,dx = \text{Area}"
        ).scale(1.2).next_to(rectangles[-1])
        
        # Riemann sum equation
        riemann_eq = MathTex(
            r"\sum_{i=1}^n f(x_i^*)\Delta x"
        ).next_to(integral_eq, UP)
 
        n_rects2 = 20
        rectangles2 = VGroup()
        dx2 = (b - a) / n_rects2
        
        for i in range(n_rects2):
            x_left = a + i * dx2
            x_right = a + (i + 1) * dx2
            x_mid = (x_left + x_right) / 2
            height = func(x_mid)
            
            rect = axes1.get_riemann_rectangles(
                graph,
                x_range=[x_left, x_right],
                dx=dx2,
                stroke_width=0.5,
                stroke_color=WHITE,
                fill_opacity=0.3,
                color=(BLUE, GREEN)
            )
            rectangles2.add(rect)
        
        
        g2 = VGroup(axes1, graph,x_label,y_label, func_label, a_dot, b_dot, a_label, b_label, area, integral_eq, rectangles,riemann_eq)
        g2.move_to(f1[2]).scale(0.4)

        g3 = VGroup(i1, eq)
        f1 = VGroup(SurroundingRectangle(g, stroke_width=2, stroke_color=TEAL, fill_color=BLACK, fill_opacity=0.5),SurroundingRectangle(g3, stroke_width=2, stroke_color=TEAL, fill_color=BLACK, fill_opacity=0.5),SurroundingRectangle(g2, stroke_width=2, stroke_color=TEAL, fill_color=BLACK, fill_opacity=0.5))
        f1.set_z_index(1)
        g.set_z_index(2)
        g2.set_z_index(2)
        g3.set_z_index(2)
        with self.voiceover(text=script[21]) as tracker:
            self.play(AnimationGroup(Create(g), DrawBorderThenFill(f1[0]),Write(g1[0]),Create(i1), Write(eq),DrawBorderThenFill(f1[1]), Write(g1[1]),FadeIn(g2),DrawBorderThenFill(f1[2]),Write(g1[2]), lag_ratio=0.6))
            
        self.add(t1,g, f1,g1, eq, i1,t2,g2)

        
        with self.voiceover(text=script[22]) as tracker:
            self.play(self.camera.frame.animate.move_to(f1[0]).scale(0.5))

        with self.voiceover(text=script[23]) as tracker:
            self.play(k.animate.set_value(0.7), run_time=2)
            self.play(k.animate.set_value(-0.7), run_time=2)
            self.play(k.animate.set_value(1.2), run_time=2)
            self.play(k.animate.set_value(0.4), run_time=2)
            self.play(k.animate.set_value(0.3), run_time=2)
            self.play(k.animate.set_value(-0.1), run_time=2)
            self.play(k.animate.set_value(1.9), run_time=2)
            self.play(k.animate.set_value(0.4), run_time=2)
            self.play(k.animate.set_value(0.4), run_time=2)


        with self.voiceover(text=script[24]) as tracker:
            self.wait(tracker.duration)

        with self.voiceover(text=script[25]) as tracker:
            self.play(self.camera.frame.animate.move_to(f1[1]))

        with self.voiceover(text=script[26]) as tracker:
            self.wait(tracker.duration)
        with self.voiceover(text=script[27]) as tracker:
            self.wait(tracker.duration)
        with self.voiceover(text=script[28]) as tracker:
            self.wait(tracker.duration)

        with self.voiceover(text=script[29]) as tracker:
            self.play(self.camera.frame.animate.move_to(f1[2]))
        g4 = VGroup(f1, g,g1,g2,g3,t2,t1)
        self.play(self.camera.frame.animate.move_to(ORIGIN).scale(1/0.5), FadeIn(black_box), FadeOut(g4, lag_ratio=0.2))

        self.wait(1)
        
        
class s4(MovingCameraScene, VoiceoverScene):
    def construct(self):

        self.set_speech_service(GTTSService())

        t1 = myt("Integral Way").to_edge(UP)
        for i in range(8):
            t1[i].set_color(YELLOW)



        with self.voiceover(text=script[30]) as tracker:
            self.play(myta(t1))


        e1 = MathTex(r"\int_{0}^{\infty} e^{-tx} dx = \frac{1}{t}")
        e2 = MathTex(r"\frac{d}{dt} \int_{0}^{\infty} e^{-tx} dx = \frac{d}{dt} \left(\frac{1}{t}\right)")
        e3 = MathTex(r"\int_{0}^{\infty} \frac{\partial}{\partial t} e^{-tx} dx = \frac{d}{dt} \left(\frac{1}{t}\right)")
        e2_dt = VGroup(e2[0][2], e2[0][3])
        e2_dx = VGroup(e2[0][11], e2[0][12])
        
        o10 = SVGMobject("PI_creature_happy").to_corner(DL)
        o11 = SVGMobject("gamma_creature").to_corner(DR).flip(DOWN)

        pib = SVGMobject("bubble_speech").next_to(o10, UP+RIGHT).scale(1.2)
        gamb = SVGMobject("bubble_speech").next_to(o11, UP+LEFT).scale(1.2).flip(DOWN)

        t10 = myt("Oh...Newton Leibniz!").move_to(pib).scale(0.5).shift(RIGHT*0.3)
        t11 = myt("Look carefully...").move_to(gamb).scale(0.5).shift(LEFT*0.3)
        t12 = myt("Dont worry...\nUse Leibniz rule").move_to(gamb).scale(0.5).shift(LEFT*0.3)
        g5 = VGroup(o10, pib,t10).scale(0.7).to_corner(DL)
        g6 = VGroup(o11, gamb,t11, t12).scale(0.7).to_corner(DR)
        t10.shift(UP*0.3+LEFT*0.1).scale(0.8)
        t11.shift(UP*0.3+RIGHT*0.1).scale(0.8)
        t12.shift(UP*0.3+RIGHT*0.1).scale(0.8)
        with self.voiceover(text=script[31]) as tracker:
            self.play(Write(e1))

        with self.voiceover(text=script[32]) as tracker:
            self.play(ReplacementTransform(e1,e2))




        with self.voiceover(text=script[33]) as tracker:
            self.play(FadeIn(o10, shift=RIGHT*2))
            self.play(Create(pib), myta(t10))

            self.wait(tracker.duration)


        with self.voiceover(text=script[34]) as tracker:
            self.wait(tracker.duration)
        with self.voiceover(text=script[35]) as tracker:
            self.play(e2.animate.set_opacity(0.3), run_time=0.3)
            self.play(e2_dt.animate.set_opacity(1).set_color(YELLOW),e2_dx.animate.set_opacity(1).set_color(TEAL))
            self.play(FadeIn(o11, shift=LEFT))
            self.play(Create(gamb), myta(t11))

        self.play(e2.animate.set_opacity(1))

        e2_d_dt = VGroup(e2[0][0],e2[0][1],e2[0][2],e2[0][3])
        e3_del = VGroup(e3[0][3],e3[0][4],e3[0][5],e3[0][6])
        e2_int = VGroup(e2[0][4],e2[0][5],e2[0][6])
        e3_int = VGroup(e3[0][0], e3[0][1], e3[0][2])

        with self.voiceover(text=script[36]) as tracker:
            self.play(ReplacementTransform(t11,t12))
            self.wait(tracker.duration)

        with self.voiceover(text=script[37]) as tracker:
            self.play(FadeOut(o10),FadeOut(o11),FadeOut(pib),FadeOut(gamb),FadeOut(t12),FadeOut(t10))
            self.wait(tracker.duration)

        with self.voiceover(text=script[38]) as tracker:
            self.play(ReplacementTransform(e2_d_dt, e3_del), e2_int.animate.move_to(e3_int), run_time=tracker.duration/2)
            self.play(ReplacementTransform(e2,e3), run_time=0.02)
        
        self.wait(1)
        with self.voiceover(text=script[39]) as tracker:
            self.play(self.camera.frame.animate.scale(0.5))



        e3_delt = VGroup(e3[0][5],e3[0][6])
        e3_t = VGroup(e3[0][8],e3[0][9])
        e3_x = e3[0][10]
        o1 = SurroundingRectangle(e3_x, stroke_color=WHITE, stroke_width=1).scale(0.8)
        t2 = myt("constant").next_to(e3, UP).scale(0.6).shift(RIGHT)
        o2 = Line(t2.get_edge_center(DOWN),o1.get_edge_center(UP), stroke_color=GREEN_D).add_tip(tip_length=0.1, tip_width=0.1)
        t2.shift(UP*0.1)

        g1 = VGroup(o1, t2, o2)

        with self.voiceover(text=script[40]) as tracker:
            self.play(e3.animate.set_opacity(0.3), run_time=0.3)
            self.play(e3_delt.animate.set_opacity(1).set_color(YELLOW),e3_t.animate.set_opacity(1).set_color(YELLOW),e3_x.animate.set_opacity(1).set_color(TEAL))
            self.play(Create(o1), Write(t2), FadeIn(o2))

        self.play(self.camera.frame.animate.scale(1/0.5), FadeOut(g1, lag_ratio=0.05))

        e4 = MathTex(r"\int_{0}^{\infty} -x e^{-tx} dx =  \frac{d}{dt} \left(\frac{1}{t}\right)")

        with self.voiceover(text=script[41]) as tracker:
            self.play(ReplacementTransform(e3,e4))


        g2 = VGroup(e4[0][i] for i in range(-9,0))
        e5 = MathTex(r"-\frac{1}{t^{2}}").move_to(g2).shift(LEFT*0.3)

        self.play(Transform(g2, e5))

        e6 = MathTex(r"\int_{0}^{\infty} x^{2} e^{-tx} dx = \frac{1 \cdot 2}{t^{3}}").scale(0.7)
        e7 = MathTex(r"-\int_{0}^{\infty} x^{3} e^{-tx} dx = -\frac{1 \cdot 2 \cdot 3}{t^{4}}").scale(0.7)
        e8 = MathTex(r"\int_{0}^{\infty} x^{4} e^{-tx} dx = \frac{1 \cdot 2 \cdot 3 \cdot 4}{t^{5}}").scale(0.7)

        

        with self.voiceover(text=script[42]) as tracker:
            self.play(e4.animate.to_corner(UL).scale(0.7))
            g3 = VGroup(e6,e7,e8).arrange(DOWN, buff=0.5).next_to(e4, DOWN, buff=0.5)
            self.play(AnimationGroup(FadeIn(e6, shift=DOWN),FadeIn(e7, shift=DOWN),FadeIn(e8, shift=DOWN), lag_ratio=0.3))

            g4 = VGroup(*[MathTex(r"\cdot") for _ in range(3)]).arrange(DOWN).next_to(g3, DOWN)

            e9 = MathTex(r"(-1)^n\int_{0}^{\infty} x^{n} e^{-tx} dx =(-1)^n \frac{1 \cdot 2 \cdot 3 \cdots n}{t^{n+1}}").next_to(g4, DOWN).shift(RIGHT)
            e9.scale(0.7)

            o3 = SurroundingRectangle(e9, stroke_color=YELLOW, stroke_width=2)
            self.play(FadeIn(g4, lag_ratio=0.3), Write(e9))
            self.play(Create(o3))

        self.wait(1.5)

        with self.voiceover(text=script[43]) as tracker:
            self.play(FadeOut(g3),FadeOut(g4), FadeOut(e4), e9.animate.scale(1/0.7).move_to(ORIGIN), o3.animate.scale(1/0.7).move_to(ORIGIN) )

        fact = VGroup(*[e9[0][i] for i in range(22,31)])

        with self.voiceover(text=script[44]) as tracker:
            self.play(e9.animate.set_opacity(0.4), run_time=0.01)
            self.play(fact.animate.set_opacity(1).set_color(YELLOW), run_time=0.2)

        e10 = MathTex(r"n!").move_to(fact)

        self.play(Transform(fact,e10))

        e11 = VGroup(e9[0][-4])
        e12 = MathTex(r"1").move_to(e11)
        e13 = VGroup(*[e9[0][i] for i in range(-1,-3)])
        e14 = e9[0][12]
        e15 = MathTex(r"1").move_to(e14).scale(0.6)
        e16 = VGroup(*[e9[0][i] for i in range(2)])
        o4 = SurroundingRectangle(e13)

        with self.voiceover(text=script[45]) as tracker:
            self.wait(tracker.duration)
        with self.voiceover(text=script[46]) as tracker:
            self.play(Transform(e11,e12))
            self.play(Transform(e14,e15))
            
        l1 = Line(e9[0][0].get_edge_center(DOWN), e9[0][4].get_edge_center(UP))
        l2 = Line(e9[0][17].get_edge_center(DOWN), e9[0][21].get_edge_center(UP))
        

        e17 = MathTex(r"\int_{0}^{\infty} x^{n} e^{-x} dx =n!")

        l3 = Line(e17[0][-1].get_edge_center(DOWN) + DOWN+RIGHT, e17[0][-1].get_edge_center(DOWN)).add_tip(tip_length=0.2, tip_width=0.2)
        l4 = Line(e17[0][-1].get_edge_center(DOWN) + DOWN*1.3+RIGHT + LEFT*2, e17[0][-1].get_edge_center(DOWN)+ LEFT*2+DOWN*0.3).add_tip(tip_length=0.2, tip_width=0.2)
        t3 = myt("continuous").scale(0.6).next_to(l4, DOWN)
        t4 = myt("discrete").scale(0.6).next_to(l3, DOWN)
        
        with self.voiceover(text=script[47]) as tracker:
            self.play(FadeIn(l1), FadeIn(l2), FadeOut(o3))
            self.play(ReplacementTransform(e9,e17), FadeOut(l1), FadeOut(l2))

        with self.voiceover(text=script[48]) as tracker:
            self.play(FadeIn(l3), FadeIn(l4))
            self.play(Write(t3), Write(t4))
                
        e18 = MathTex(r"\int_{0}^{\infty} x^{n-1} e^{-x} dx =(n-1)!")
        e19 = VGroup(e18[0][-1],e18[0][-2],e18[0][-3],e18[0][-4],e18[0][-5],e18[0][-6])
        e20 = MathTex(r"\Gamma(n)").move_to(e19)
        

        t5 = myt("Gamma Function").move_to(t1)
        for i in range(5):
            t1[i].set_color(YELLOW)

        with self.voiceover(text=script[49]) as tracker:
            self.play(ReplacementTransform(e17, e18))

        with self.voiceover(text=script[50]) as tracker:
            self.wait(tracker.duration)

        with self.voiceover(text=script[51]) as tracker:
            self.play(Transform(e19,e20), FadeOut(t1, lag_ratio=0.1), Write(t5))

        e21 = MathTex(r"\Gamma(n+1) = \int_{0}^{\infty} x^{n} e^{-x} dx")
        self.play(ReplacementTransform(e18,e21))
        self.play(e21.animate.next_to(t5, DOWN), FadeOut(t3), FadeOut(t4), FadeOut(l3), FadeOut(l4))

        self.wait(1)


        

class s5(MovingCameraScene, VoiceoverScene):
    def construct(self):

        self.set_speech_service(GTTSService())

        t1 = myt("Gamma Function").to_edge(UP)
        e1 = MathTex(r"\Gamma(n+1) = \int_{0}^{\infty} x^{n} e^{-x} dx").next_to(t1,DOWN)
        for i in range(5):
            t1[i].set_color(YELLOW)
        

        t2 = myt("Integration by parts : ").next_to(e1, DOWN).shift(LEFT*4).scale(0.7)
        start = MathTex(
            r"I(n) = \int_{0}^{\infty} x^{n-1} e^{-x} \, dx"
        ).next_to(t2).shift(UP)
        

        ibp_step = MathTex(
            r"u = x^{n-1},\quad dv = e^{-x} dx\\",
            r"du = (n-1)x^{n-2} dx,\quad v = -e^{-x}"
        )
        ibp_step.next_to(start, DOWN)
        

        formula = MathTex(
            r"\int u\, dv = uv - \int v\, du"
        )
        formula.next_to(ibp_step, DOWN)
        

        apply = MathTex(
            r"I(n) = \left[-x^{n-1}e^{-x}\right]_0^{\infty}",
            r"- \int_0^\infty (-e^{-x})(n-1)x^{n-2}dx"
        )
        apply.next_to(formula, DOWN)
        

        simplify = MathTex(
            r"I(n) = 0 + (n-1) \int_0^{\infty} x^{n-2} e^{-x} dx"
        )
        simplify.next_to(apply, DOWN)
        
        final = MathTex(
            r"I(n) = (n-1) I(n-1)"
        )
        final.next_to(simplify, DOWN)

        g1 = VGroup(start, ibp_step,formula, apply, simplify, final).scale(0.6)
        
        self.add(t1, e1)

        with self.voiceover(text=script[52]) as tracker:
            self.play(Write(t2))
        e2 = MathTex(r"\Gamma(n+1) = n\Gamma(n)").move_to(g1)
        
        with self.voiceover(text=script[53]) as tracker:
            self.play(FadeIn(g1, shift=DOWN, lag_ratio=0.1))
            self.wait(4)

        with self.voiceover(text=script[54]) as tracker:
            self.play(ReplacementTransform(g1, e2))
            self.play(FadeOut(t2, lag_ratio=0.1), e2.animate.shift(LEFT*3))
            
        with self.voiceover(text=script[55]) as tracker:
            t3 = myt("or").next_to(e2, buff=0.7).scale(0.7).set_color(TEAL)
            e3 = MathTex(r"n! = n(n-1)!").next_to(t3, buff=0.7)
            t4 = myt("Recursion Property").next_to(t3, DOWN).shift(DOWN*0.3)
            o1 = SurroundingRectangle(VGroup(t3,e2,e3))

            self.play(myta(t3), myta(e3), Create(o1), myta(t4))

        with self.voiceover(text=script[56]) as tracker:
            self.wait(tracker.duration)

        self.wait(1)

class s6(MovingCameraScene, VoiceoverScene):
    def construct(self):

        self.set_speech_service(GTTSService())

        with self.voiceover(text=script[57]) as tracker:
            self.wait(tracker.duration)

        with self.voiceover(text=script[58]) as tracker:
            self.wait(tracker.duration)
        
        with self.voiceover(text=script[59]) as tracker:
            self.wait(tracker.duration)



        
        t1 = MathTex(r"1\frac{1}{2} = \frac{3}{2}").to_edge(UP)
        t2 = MathTex(r"\left(\frac{3}{2}\right)! = \frac{3}{2} \left( \frac{3}{2} - 1\right)!").next_to(t1, DOWN)
        t3 = MathTex(r"= \frac{3}{2} \left( \frac{1}{2}\right)!").next_to(t2, DOWN)
        t4 = MathTex(r"\left(\frac{1}{2}\right)! = \Gamma\left(1 + \frac{1}{2}\right) = \frac{1}{2}\Gamma\left(\frac{1}{2}\right)").next_to(t3, DOWN)
        g1 = VGroup(t1,t2,t3,t4).scale(0.8).to_edge(LEFT)
        o1 = Line([0,3.3,0], [0,-3.3,0], stroke_color=TEAL)

        title = Text("Derivation of Γ(1/2)", font_size=36).to_edge(UP).shift(UP*3.5).shift(RIGHT*3)
        
        # Right side: Gamma(1/2) derivation
        step1 = MathTex(r"\Gamma\left(\frac12\right) = \int_0^\infty x^{-1/2} e^{-x} dx")
        step1.next_to(title, DOWN, buff=0.5)

        step2 = MathTex(r"x = t^2,\quad dx = 2t\, dt")
        step2.next_to(step1, DOWN, buff=0.3)

        step3 = MathTex(r"\Rightarrow x^{-1/2} = t^{-1}")
        step3.next_to(step2, DOWN, buff=0.3)

        step4 = MathTex(r"\Gamma\left(\frac12\right) = \int_0^\infty t^{-1} e^{-t^2} \cdot 2t\, dt")
        step4.next_to(step3, DOWN, buff=0.3)

        step5 = MathTex(r"= 2 \int_0^\infty e^{-t^2} dt")
        step5.next_to(step4, DOWN, buff=0.3)

        step6 = MathTex(r"\int_0^\infty e^{-t^2} dt = \frac{\sqrt{\pi}}{2}")
        step6.next_to(step5, DOWN, buff=0.3)

        step7 = MathTex(r"\Gamma\left(\frac12\right) = 2 \cdot \frac{\sqrt{\pi}}{2} = \sqrt{\pi}")
        step7.next_to(step6, DOWN, buff=0.3)

        step8 = MathTex(r"\text{So: } \left(\frac12\right)! = \Gamma\left(\frac32\right) = \frac12 \cdot \sqrt{\pi}")
        step8.next_to(step7, DOWN, buff=0.5)

        step9 = MathTex(r"\left(\frac12\right)! = \frac{\sqrt{\pi}}{2}")
        step9.next_to(step8, DOWN, buff=0.5)
        
        g2 = VGroup(title, step1, step2, step3, step4, step5, step6, step7, step8, step9).scale(0.5)
        


        with self.voiceover(text=script[60]) as tracker:
            self.play(myta(t1))
        with self.voiceover(text=script[61]) as tracker:
            self.play(myta(t2))
            self.play(myta(t3))

        with self.voiceover(text=script[62]) as tracker:
            self.play(Write(t4))
        
        with self.voiceover(text=script[63]) as tracker:
            self.play(Create(o1))
            self.play(FadeIn(g2, lag_ratio=0.5), run_time=3)
        
        with self.voiceover(text=script[64]) as tracker:
            self.wait(tracker.duration)

        o2 = SurroundingRectangle(step9)

        with self.voiceover(text=script[65]) as tracker:
            self.play(Create(o2))

        g3 = VGroup(g2, t1,t2,t3,t4,o1,o2)
        t5 = MathTex(r"\left(\frac{3}{2}\right)! = \frac{3}{2} \frac{\sqrt{\pi}}{2}")
        t6 = MathTex(r"\left(\frac{3}{2}\right)! = \frac{3\sqrt{\pi}}{4}")
        with self.voiceover(text=script[66]) as tracker:
            self.play(ReplacementTransform(g3, t5))
            self.wait(1)
            self.play(ReplacementTransform(t5, t6))

        i1 = SVGMobject("PI_creature_normal").to_corner(DR).flip(DOWN)
        i2 = SVGMobject("gamma_creature_sassy").to_corner(DL)
        bubble2 = SVGMobject("bubble_thought").next_to(i2, UP+RIGHT).scale(1.2)
        bubble1 = SVGMobject("bubble_thought").next_to(i1, UP+LEFT).scale(1.2).flip(DOWN)
        t7 = myt("I knew it \nall the way along").move_to(bubble2).scale(0.5).shift(RIGHT*0.3)
        t8 = myt("cool...\nbut why Pi??").move_to(bubble1).scale(0.5).shift(LEFT*0.3)
        t9 = myt("Its area under\nthe curve").move_to(bubble2).scale(0.5).shift(RIGHT*0.3)
        t10 = myt("what curve?").move_to(bubble1).scale(0.5).shift(LEFT*0.3)
        t11 = myt("look at your\nright").move_to(bubble2).scale(0.5).shift(RIGHT*0.3)
        with self.voiceover(text=script[67]) as tracker:
            self.play(t6.animate.to_edge(UP))
            self.play(FadeIn(i2, shift=RIGHT))
            self.play(FadeIn(bubble2), myta(t7))

        with self.voiceover(text=script[68]) as tracker:
            self.play(FadeIn(i1, shift=LEFT))
            self.play(Create(bubble1), Write(t8))




        axes = Axes(
            x_range=[0, 6, 1],
            y_range=[0, 3, 1],
            x_length=8,
            y_length=5,
            axis_config={"color": WHITE},
            tips=False,
        ).next_to(i2).shift(UP*1.5).shift(RIGHT*14)
        axes_labels = axes.get_axis_labels(x_label="x", y_label="f(x)")
        
        # Define the function f(x) = x^(-1/2) * e^(-x)
        def gamma_integrand(x):
            return x**(-0.5) * np.exp(-x)
        
        # Create the curve
        curve = axes.plot(
            gamma_integrand,
            x_range=[0.1, 6, 0.01],  # Start from small positive to avoid singularity
            color=YELLOW,
            stroke_width=3
        )
        
        # Label the function
        func_label = MathTex(r"f(x) = x^{-1/2} e^{-x}", font_size=24)
        func_label.next_to(curve, UP).scale(2).shift(DOWN*2)
        
        # Highlight the area under the curve (from 0 to infinity)
        # We'll fill up to x=6 as approximation for visualization
        area = axes.get_area(
            curve,
            x_range=(0.1, 6),
            color=BLUE,
            opacity=0.5
        )
        
        # Add the integral representation
        integral_text = MathTex(
            r"\Gamma\left(\frac{1}{2}\right) = \int_0^\infty x^{-1/2} e^{-x} dx",
            font_size=28
        )
        integral_text
        
        # Add the result
        result_text = MathTex(
            r"= \sqrt{\pi} \approx 1.77245",
            font_size=28
        )
        result_text.next_to(integral_text, DOWN)

        self.add(axes, curve, area,func_label)

        with self.voiceover(text=script[69]) as tracker:
            self.play(FadeOut(t7, lag_ratio=0.1), myta(t9))
            self.play(FadeOut(t8, lag_ratio=0.1), myta(t10))
            self.play(FadeOut(t9, lag_ratio=0.1), myta(t11))

        t12 = myt("But theres no\ncircle in there..").move_to(bubble1).scale(0.5).shift(LEFT*0.3)
        i3 = SVGMobject("PI_creature_terribly_awkward_and_confused").move_to(i1).flip(DOWN)

        with self.voiceover(text=script[70]) as tracker:

            self.play(self.camera.frame.animate.move_to(axes))
            self.wait(1)
            self.play(self.camera.frame.animate.move_to(ORIGIN))
            self.play(ReplacementTransform(i1,i3), myta(t12), FadeOut(t10))
            self.remove(axes, curve, area,func_label)

        with self.voiceover(text=script[71]) as tracker:
            self.play(self.camera.frame.animate.move_to(i1).scale(0.7))

        
        self.wait(10)
        
        




        
        

        

        

        