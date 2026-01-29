from manim import*


class ProcessBox(Scene):
    '''creates a text and rectangle around it, to show process 
    '''
    def __init__(self,text, pos=[0,0,0], fillcolor = TEAL, text_size= 1,**kwargs ):
        super().__init__(**kwargs)
        self.text = Text(text).move_to(pos).scale(text_size)

        rect_points = [self.text.get_corner(UL)+[-0.2,0.2,0],
                        self.text.get_corner(UR)+[0.2,0.2,0],
                        self.text.get_corner(DR)+[0.2,-0.2,0],
                        self.text.get_corner(DL)+[-0.2,-0.2,0] ]
        
        self.rect = Polygon(*rect_points,fill_color = fillcolor, fill_opacity=0.5, stroke_width=0).move_to(self.text.get_center())

        self.text.set_z_index(1)
        self.rect.set_z_index(0)
        self.final = VGroup(self.text, self.rect)
        
    def write_text(self, runtime=1):
        return Write(self.text, run_time=runtime)
    def create_rect(self, runtime=1):
        return DrawBorderThenFill(self.rect, run_time=runtime)
    def createall(self, runtime=1):
        return AnimationGroup(
            self.create_rect(),
            self.write_text()
        )
    def move(self, pos):
        return AnimationGroup(self.final.animate.move_to(pos))
    def nextto(self, mob, buff=0):
        return self.final.next_to(mob, buff=buff)
    def nextto_to(self, mob, side,buff=0):
        return self.final.next_to(mob, side, buff=buff)
    def getedge(self, side):
        return self.rect.get_edge_center(side)
    def scale(self, factor):
        return self.final.scale(factor)
    def change_text(self, newtext, runtime=1):
        self.newt = Text(newtext).move_to(self.text.get_center()).scale(self.text.get_height()/Text(newtext).get_height())
        
        anim = ReplacementTransform(self.text, self.newt, run_time=runtime)
        self.text = self.newt
        self.final = VGroup(self.rect, self.text)
        return anim
    def new_text_location(self):
        
        return self.newt.get_center()
    def highlight(self):
        return AnimationGroup(self.rect.animate.set_opacity(0.5), self.text.animate.set_opacity(1))
    def dehighlight(self):
        return AnimationGroup(self.rect.animate.set_opacity(0.1), self.text.animate.set_opacity(0.1))    

    
class ConditionBox(Scene):
    def __init__(self, text, pos=[0,0,0],text_size=1, object_size=1 ,color=YELLOW, **kwargs):
        super().__init__(**kwargs)
        self.text = Text(text).move_to(pos).scale(text_size)
        th = self.text.get_height()
        tw= self.text.get_width()

        diamond_points = [self.text.get_center()+[0,(th+tw)/2+0.2,0],
                        self.text.get_center()+[-(th+tw)/2-0.2,0,0],
                        self.text.get_center()+[0,-(th+tw)/2-0.2,0],
                        self.text.get_center()+[(th+tw)/2+0.2,0,0] ]
        
        self.diamond = Polygon(*diamond_points,fill_color = color, fill_opacity=0.5, stroke_width=0).move_to(self.text.get_center())

        self.text.set_z_index(1)
        self.diamond.set_z_index(0)
        self.final = VGroup(self.text, self.diamond).scale(object_size)

    def create_diamond(self):
        return DrawBorderThenFill(self.diamond)
    def write_text(self):
        return  Write(self.text)
    def create_all(self):
        return AnimationGroup(self.create_diamond(), self.write_text())
    def nexto(self, mob, dirn=RIGHT, buff=0):
        return self.final.next_to(mob, dirn,buff=buff)
    def scale(self, factor):
        return self.final.scale(factor) 
    def getedge(self, side):
        return self.diamond.get_edge_center(side)
    def change_text(self, newtext, runtime=1):
        self.newt = Text(newtext).move_to(self.text.get_center()).scale(self.text.get_height()/Text(newtext).get_height())
        
        anim = ReplacementTransform(self.text, self.newt, run_time=runtime)
        self.text = self.newt
        self.final = VGroup(self.text, self.diamond)
        return anim
    def new_text_location(self):
        
        return self.newt.get_center()
    def highlight(self):
        return AnimationGroup(self.diamond.animate.set_opacity(0.5), self.text.animate.set_opacity(1))
    def dehighlight(self):
        return AnimationGroup(self.diamond.animate.set_opacity(0.1), self.text.animate.set_opacity(0.1))
#copy this into construct function in  order to create shorthands

class c60(ThreeDScene):
    def __init__(self):

        def drawline(dots,p,q):
            return Line(dots[p].get_center(), dots[q].get_center(), color=ORANGE, stroke_width=1.5)
        
        
        phi = (1 + 5**0.5) / 2
        self.vertices = np.array([
            # Group 1: Even permutations of (0, ±1, ±3phi) - 12 vertices
            [0, 1, 3*phi], [0, 1, -3*phi], [0, -1, 3*phi], [0, -1, -3*phi],
            [3*phi, 0, 1], [3*phi, 0, -1], [-3*phi, 0, 1], [-3*phi, 0, -1],
            [1, 3*phi, 0], [1, -3*phi, 0], [-1, 3*phi, 0], [-1, -3*phi, 0],

            # Group 2: Even permutations of (±1, ±(2+phi), ±2phi) - 24 vertices
            [1, 2+phi, 2*phi], [1, 2+phi, -2*phi], [1, -(2+phi), 2*phi], [1, -(2+phi), -2*phi],
            [-1, 2+phi, 2*phi], [-1, 2+phi, -2*phi], [-1, -(2+phi), 2*phi], [-1, -(2+phi), -2*phi],
            [2*phi, 1, 2+phi], [2*phi, 1, -(2+phi)], [2*phi, -1, 2+phi], [2*phi, -1, -(2+phi)],
            [-2*phi, 1, 2+phi], [-2*phi, 1, -(2+phi)], [-2*phi, -1, 2+phi], [-2*phi, -1, -(2+phi)],
            [2+phi, 2*phi, 1], [2+phi, 2*phi, -1], [2+phi, -2*phi, 1], [2+phi, -2*phi, -1],
            [-(2+phi), 2*phi, 1], [-(2+phi), 2*phi, -1], [-(2+phi), -2*phi, 1], [-(2+phi), -2*phi, -1],

            # Group 3: Even permutations of (±phi, ±2, ±phi^3) - 24 vertices
            [phi, 2, 2*phi+1], [phi, 2, -(2*phi+1)], [phi, -2, 2*phi+1], [phi, -2, -(2*phi+1)],
            [-phi, 2, 2*phi+1], [-phi, 2, -(2*phi+1)], [-phi, -2, 2*phi+1], [-phi, -2, -(2*phi+1)],
            [2*phi+1, phi, 2], [2*phi+1, phi, -2], [2*phi+1, -phi, 2], [2*phi+1, -phi, -2],
            [-(2*phi+1), phi, 2], [-(2+phi+1), phi, -2], [-(2*phi+1), -phi, 2], [-(2*phi+1), -phi, -2],
            [2, 2*phi+1, phi], [2, 2*phi+1, -phi], [2, -(2*phi+1), phi], [2, -(2*phi+1), -phi],
            [-2, 2*phi+1, phi], [-2, 2*phi+1, -phi], [-2, -(2*phi+1), phi], [-2, -(2*phi+1), -phi]
        ])

        self.nums = VGroup()
        self.lines = VGroup()

        self.dots = VGroup(*[Dot(i, color=ORANGE).scale(4) for i in self.vertices])
        self.dots.scale(0.7)

        self.points = [[0, 2],[25,49],[49,33],[0, 36],[0, 40],[1, 3],[1, 37],[1, 41],[2, 38],[2, 42],[3, 39],[3, 43],[4, 5],[4, 44],[4, 46],[5, 45],[5, 47],[6, 7],[6, 48],[6, 50],[7, 49],[7, 51],[8, 10],[8, 52],[8, 53],[9, 11],[9, 54],[9, 55],[10, 56],[10, 57],[11, 58],[11, 59],[12, 16],[12, 36],[12, 52],[13, 17],[13, 37],[13, 53],[14, 18],[14, 38],[14, 54],[15, 19],[15, 39],[15, 55],[16, 40],[16, 56],[17, 41],[17, 57],[18, 42],[18, 58],[19, 43],[19, 59],[20, 22],[20, 36],[20, 44],[21, 23],[21, 37],[21, 45],[22, 38],[22, 46],[23, 39],[23, 47],[24, 26],[24, 40],[24, 48],[25, 27],[25, 41],[26, 42],[26, 50],[27, 43],[27, 51],[28, 29],[28, 44],[28, 52],[29, 45],[29, 53],[30, 31],[30, 46],[30, 54],[31, 47],[31, 55],[32, 33],[32, 48],[32, 56],[33, 57],[34, 35],[34, 50],[34, 58],[35, 51],[35, 59]]
        
        for i in self.points:
            self.lines.add(drawline(self.dots,i[0],i[1]))

        self.c60 = VGroup(self.dots, self.lines)
        
    def get_c60(self):
        return self.c60
    
class JEEAdvIntro(Scene):
    def __init__(self):
        self.t = MathTex(r"\text{AD} \sqrt{\text{ANCED}}").scale(0.5).set_color(RED).shift(UP*0.3)
        
        self.u = Text("J", font="marcellus", weight=BOLD, color=RED).next_to(self.t, UP+DOWN*0.6).shift(LEFT)
        self.a = MathTex(r"\mathrm{\varepsilon\varepsilon}").next_to(self.u).scale(2).set_color(RED)
        self.b1 = Text("2", font="marcellus").next_to(self.t, DOWN).set_color("#ECAE32")
        self.b2 = c60().get_c60().next_to(self.b1).scale(0.06).shift(LEFT*3.6)
        self.b3 = Text("25", font="marcellus").next_to(self.b2).set_color("#ECAE32").shift(LEFT*0.25)
        self.b = VGroup(self.b1,self.b3)
        self.g = VGroup(self.t,self.u,self.a,self.b,self.b2).scale(1.5)
    
    def start(self, scene):
        return [scene.play(GrowFromCenter(self.u), FadeIn(self.a, shift=RIGHT), Write(self.t), Write(self.b),Create(self.b2), run_time=1.5)]
        
    
    def end(self, scene):
        def fader(mob, dt):
            
            
            # Increment mob's fade_time attribute
            if not hasattr(mob, 'fade_time'):
                mob.fade_time = 0
            
            mob.fade_time += dt
            
            # Calculate opacity (1 to 0 over fade_duration)
            opacity = max(0, 1 - mob.fade_time/2)
            mob.set_opacity(opacity)
            
            # Remove updater when faded out
            if opacity <= 0:
                mob.remove_updater(fader)
        for i in self.g:
            i.add_updater(fader)
        return [scene.play(scene.camera.frame.animate.scale(0.1).move_to(self.b2), run_time=2)]
    

def glowdot(mob,ocity=1, rad=1, color=TEAL):
    glow_group = VGroup()
    for idx in range(60):
        new_circle = Circle(radius = rad*(1.002**(idx**2))/400, stroke_width=0, fill_color=color, fill_opacity=(0.2-idx/300)*ocity).move_to(mob)
        glow_group.add(new_circle)
        
    return glow_group

def StartProcess(size=1):
    t = Text("Start")
    s = Circle(radius = t.get_width()/2+0.2, fill_color=GREEN,stroke_width=0,stroke_opacity=0.7, fill_opacity=0.7)
    t.set_z_index(1)
    s.set_z_index(0)
    final = VGroup(t,s).scale(size)
    return final

def EndProcess(size=1):
    t = Text("End")
    s = Circle(radius = t.get_width()/2+0.2, fill_color=RED,stroke_width=0, fill_opacity=0.7)
    t.set_z_index(1)
    s.set_z_index(0)
    final = VGroup(t,s).scale(size)
    return final

def underline(mob, color, width):
    return Line(np.array(mob.get_corner(DL)) + np.array(0.05,0.05,0), np.array(mob.get_corner(DR))+ np.array(-0.05,0.05,0), stroke_color=color, stroke_width=width)

    
