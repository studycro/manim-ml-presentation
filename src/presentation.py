from manim import *
from manim_presentation import Slide
from manim_ml.neural_network import (
    NeuralNetwork,
    FeedForwardLayer,
    Convolutional2DLayer,
    
)

Text.set_default(font="DejaVu Sans Mono")

config.pixel_width = 3840
config.pixel_height = 2160	
config.frame_width = 16
config.frame_height = 9

TITLE_COLOR = "#4A90D9"
HIGHLIGHT_COLOR = "#F5A623"
MANIM_BLUE = "#58C4DD"
PYTORCH_ORANGE = "#EE4C2C"


class ManimMLPresentation(Slide):
    def construct(self):
        self.title()
        self.overview()
        self.manim_family()
        self.quality_goals()
        self.use_cases_randbedingungen()
        self.architecture()
        self.vergleich_pytorch()
        self.code_example()
        self.datenfluss()
        self.features()
        self.summary()
        self.end()
        self.wait(0.1)

    def slide_break(self):
        self.pause()

    def _vmobject_family(self, mobject):
        if mobject is None:
            return []
        try:
            fam = mobject.family_members_with_points()
        except Exception:
            fam = []
        if not fam:
            try:
                fam = getattr(mobject, "submobjects", [])
            except Exception:
                fam = []
        targets = [sm for sm in fam if isinstance(sm, VMobject)]
        seen = set()
        uniq = []
        for t in targets:
            if id(t) not in seen:
                uniq.append(t)
                seen.add(id(t))
        return uniq

    def add_safe(self, mobject):
        if mobject is not None:
            self.add(mobject)

    def fadeout_and_remove(self, *mobjects, run_time=0.6):
        mobs = [m for m in mobjects if m is not None]
        if not mobs:
            return

        fade_targets = []
        for m in mobs:
            if isinstance(m, VMobject):
                fade_targets.append(m)
            else:
                fade_targets.extend(self._vmobject_family(m))

        if fade_targets:
            self.play(*[FadeOut(t) for t in fade_targets], run_time=run_time)

        for m in mobs:
            if hasattr(m, "clear_updaters"):
                try:
                    m.clear_updaters()
                except Exception:
                    pass
            self.remove(m)

    def title(self):
        title = Text("ManimML", font_size=96, color=MANIM_BLUE, weight=BOLD)
        subtitle = Text(
            "Machine Learning (ML) Visualisierung mit Animationen", font_size=36, color=WHITE
        )
        author = Text("Ron Rödel, Marco Romero Gonzalez", font_size=24, color=GRAY)
        title_group = VGroup(title, subtitle, author).arrange(DOWN, buff=0.5)
        self.play(Write(title, run_time=1.5))
        self.play(FadeIn(subtitle, shift=UP))
        self.play(FadeIn(author, shift=UP))
        self.pause()
        self.fadeout_and_remove(title_group)
        self.slide_break()

    def overview(self):
        header = self.create_header("Was ist ManimML, wozu ist es gut ?")
        self.play(FadeIn(header))
        self.pause()
        features = VGroup(
            Text("[+]  Open-Source Python-Bibliothek", font_size=28, color=GREEN),
            Text("[+]  PyTorch-ähnliche Syntax", font_size=28, color=GREEN),
            Text("[+]  Automatische Animationsgenerierung", font_size=28, color=GREEN),
            Text("[+]  Visualisierung von ML-Konzepten", font_size=28, color=GREEN),
            Text("[+]  Basiert auf Manim Community", font_size=28, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        stats_title = Text("Statistiken", font_size=24, color=MANIM_BLUE, weight=BOLD)
        stats = VGroup(
            Text("3.300+ GitHub Stars", font_size=20),
            Text("MIT Lizenz", font_size=20),
            Text("Issues open: 23", font_size=20),
            Text("Latest Release: 22.03.2023", font_size=20),
            Text("Last commit: 04.11.2023", font_size=20),
        ).arrange(DOWN, buff=0.15)
        stats_group = VGroup(stats_title, stats).arrange(DOWN, buff=0.3)
        stats_box = SurroundingRectangle(stats_group, color=MANIM_BLUE, buff=0.3)
        stats_with_box = VGroup(stats_box, stats_group)
        content = (
            VGroup(features, stats_with_box)
            .arrange(RIGHT, buff=1.5)
            .next_to(header, DOWN, buff=0.8)
        )
        self.play(FadeIn(features, shift=UP))
        self.pause()
        self.play(FadeIn(stats_with_box, shift=LEFT))
        self.pause()
        self.fadeout_and_remove(header, content)
        self.slide_break()

    def manim_family(self):
        header = self.create_header("Die Manim-Familie")
        self.play(FadeIn(header))
        self.pause()
        box_3b1b = self.create_info_box(
            "ManimGL", "3b1b/manim", "Grant Sandersons\npersönliche Version", color=BLUE
        )
        box_community = self.create_info_box(
            "Manim Community",
            "pip install manim",
            "Stabil, dokumentiert\nFür Einsteiger",
            color=GREEN,
        )
        box_ml = self.create_info_box(
            "ManimML",
            "pip install manim-ml",
            "ML-Visualisierung",
            color=HIGHLIGHT_COLOR,
        )
        box_extentions = self.create_info_box(
            "Erweiterungen",
            "",
            "",
            color= PINK
        )
        box_presentation = self.create_info_box(
            "manim-presentation",
            "pip install manim-presentation",
            "",
            color=RED_D
        )

        boxes = VGroup(box_3b1b)
        boxes.next_to(header, DOWN, buff=0.7)
        boxes.to_edge(LEFT)
        box_community.next_to(header,DOWN, buff=0.7)
        boxes += box_community
        boxes_under_boxes = VGroup(box_extentions).arrange(RIGHT, buff=0.6)
        box_right_boxes = VGroup(box_ml, box_presentation).arrange(DOWN, buff=1.0)
        boxes_under_boxes.next_to(box_community, DOWN, buff=1)
        box_right_boxes.next_to(boxes_under_boxes, RIGHT, buff=1.5)
        arrow1 = Arrow(
            box_3b1b.get_right(),
            box_community.get_left(),
            color=GRAY,
            buff=0.1,
            max_tip_length_to_length_ratio=0.15,
            stroke_width=3
        )
        arrow2 = Arrow(
            box_community.get_bottom(),
            boxes_under_boxes.get_top(),
            color=GRAY,
            buff=0.1,
            max_tip_length_to_length_ratio=0.15,
            stroke_width=3,
            max_stroke_width_to_length_ratio=6
        )
        arrow3 = Arrow(
            box_extentions.get_right(),
            box_ml.get_left(),
            color=GRAY,
            buff=0.1,
            max_tip_length_to_length_ratio=0.15,
            stroke_width=3
        )
        arrow4 = Arrow(
            box_extentions.get_right(),
            box_presentation.get_left(),
            color=GRAY,
            buff=0.1,
            max_tip_length_to_length_ratio=0.15,
            stroke_width=3,
        )
        fork_label = Text("Fork 2020", font_size=16, color=GRAY).next_to(
            arrow1, UP, buff=0.1
        )
        extends_label = Text("erweitert", font_size=16, color=GRAY).next_to(
            arrow2, LEFT, buff=0.1
        )
        self.play(FadeIn(box_3b1b, shift=DOWN))
        self.pause()
        self.play(
            GrowArrow(arrow1), FadeIn(fork_label), FadeIn(box_community, shift=DOWN)
        )
        self.pause()
        self.play(GrowArrow(arrow2),FadeIn(boxes_under_boxes), FadeIn(extends_label))
        self.pause()
        self.play(GrowArrow(arrow3),GrowArrow(arrow4),FadeIn(box_right_boxes))
        self.pause()
        self.fadeout_and_remove(
            header, boxes, arrow1, arrow2, fork_label, extends_label, boxes_under_boxes, box_right_boxes, arrow4, arrow3
        )
        self.slide_break()

    def quality_goals(self):
        header = self.create_header("Quality Goals")
        self.play(FadeIn(header))
        self.slide_break()
        data = [
            ["reliable", "ja (bei reinem ML-Use-Case)",
            "Für reine ManimML-NN-Animationen \n \nreproduzierbar korrekte/erwartete Ausgabe."],
            ["flexible", "nein",
            "Nicht kompatibel mit aktuellen Manim-Versionen;\n \nErweiterungen/Integration nur eingeschränkt möglich."],
            ["efficient", "nicht evaluiert",
            "Keine systematischen Benchmarks; \n\nläuft funktional auch auf Laptop-Hardware."],
            ["usable", "ja (wenn Setup stabil läuft)",
            "Nach erfolgreichem Setup unkomplizierte Nutzung;\n \nAPI/Workflow ähnlich zu Manim und PyTorch."],
            ["suitable", "ja",
            "Akkurate Animationen; \n\nErstellung analog zu Manim-Animationen, \n\nNN-Definitionen PyTorch-nah."],
            ["operable", "eingeschränkt",
            "Benötigt ältere Manim-Version; \n\nerschwert Installation, Wartung und Betrieb."],
        ]

        t = Table(
            data,
            col_labels=[
                Text("Kriterium", font_size=26),
                Text("Bewertung", font_size=26),
                Text("Technische Begründung", font_size=26),
            ],
            include_outer_lines=True,
            line_config={"stroke_width": 2},
            element_to_mobject=lambda s: Paragraph(s, font_size=23, alignment="left"),
        )

        t.scale(0.6)
        t.next_to(header, DOWN, buff=0.4)

        self.play(FadeIn(t))
        self.slide_break()
        source_title = Text("Referenz:", font_size=20, color=GRAY)
        source = Text(
            "https://quality.arc42.org/", font_size=18, color=MANIM_BLUE
        )
        source_group = VGroup(source_title, source).arrange(DOWN, buff=0.15)
        source_group.to_corner(UL, buff=0.5)
        self.play(FadeIn(source_group))
        self.slide_break()

        self.fadeout_and_remove(header, t, source_group)
        self.slide_break()

    def use_cases_randbedingungen(self):
        header = self.create_header("Use Cases/Randbedingungen")
        self.play(FadeIn(header))
        self.pause()
        anw_title = Text("Anwendungsfälle:", font_size=26, color=GREEN, weight=BOLD)
        anw_items = VGroup(
            Text("-> Lehrvideos & Online-Kurse", font_size=22),
            Text("-> Inhalte für Paper", font_size=22),
            Text("-> YouTube-Content", font_size=22),
            Text("-> Stakeholder-Präsentationen", font_size=22),
            Text("-> Bedingt für UML", font_size=22),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2, center=False)
        use_cases = VGroup(anw_title, anw_items).arrange(
            DOWN, aligned_edge=LEFT, buff=0.2, center=False
        )
        content_anw = VGroup(use_cases).next_to(header, DOWN, buff=0.5).arrange(LEFT, buff=0.3, aligned_edge=UP, center=False).to_edge(LEFT)
        self.play(FadeIn(use_cases, shift=LEFT))
        self.pause()

        ran_title = Text("Randbedingungen:", font_size=26, color=GREEN, weight=BOLD)
        ran_items = VGroup(
            Text("-> Manim", font_size=22),
            Text("-> Python", font_size=22),
            Text("-> Versionierung", font_size=22),
            Text("-> Extensions/Kompatibilität", font_size=22),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2, center=False)
        ran = VGroup(ran_title, ran_items).arrange(
            DOWN, aligned_edge=LEFT, buff=0.3, center=False
        )
        content_ran = VGroup(ran).next_to(header, DOWN, buff=0.5).arrange(LEFT, buff=0.5, aligned_edge=UP, center=False).to_edge(RIGHT)
        self.play(FadeIn(ran, shift=LEFT))
        self.slide_break()

        self.fadeout_and_remove(header, content_anw, content_ran)
        self.slide_break()

    def architecture(self):
        header = Text(
            "Bausteinsicht – Gesamtsystem",
            font_size=44,
            color=TITLE_COLOR,
            weight=BOLD,
        ).to_edge(UP, buff=0.35)

        box_manimml = Rectangle(width=16.5, height=5.0, color=WHITE)
        box_manimml.set_fill(WHITE, opacity=0.06)

        label_manimml = Text("ManimML", font_size=34, color=MANIM_BLUE, weight=BOLD)
        label_manimml.move_to(box_manimml.get_top() + DOWN * 0.45)

        w, h = 3.55, 2.25
        nn = self._arch_module_box("neural_network", ["layers", "architectures", "animations", "activation_functions"], w, h, MANIM_BLUE)
        dt = self._arch_module_box("decision_tree", ["keine Betrachtung"], w, h, PINK)
        df = self._arch_module_box("diffusion", ["keine Betrachtung"], w, h, HIGHLIGHT_COLOR)
        ut = self._arch_module_box("utils", ["testing", "colorschemes", "mobjects"], w, h, GREEN_C)

        modules = VGroup(nn, df, dt, ut).arrange(RIGHT, buff=0.55)
        modules.move_to(box_manimml.get_center() + DOWN * 0.25)

        arrow_down = Arrow(
            start = box_manimml.get_bottom() + DOWN * 1.2,
            end = box_manimml.get_bottom(),
            color=GRAY,
            max_tip_length_to_length_ratio=2,
            stroke_width = 18,
            max_stroke_width_to_length_ratio = 18,
            buff=0.1
        )
    
        manim_box = Rectangle(width=16.5, height=1.2, color=WHITE)
        manim_box.set_fill(WHITE, opacity=0.06)
        manim_box.next_to(arrow_down, DOWN, buff=0.2)

        manim_label = Text("Manim Community Library", font_size=30, color=WHITE, weight=BOLD).move_to(manim_box)

        diagram = VGroup(box_manimml, label_manimml, modules, arrow_down, manim_box, manim_label)
        diagram.next_to(header, DOWN, buff=0.45).move_to(ORIGIN + DOWN * 0.2)

        diagram.scale_to_fit_width(config.frame_width - 1.0)
        if diagram.get_bottom()[1] < (-config.frame_height / 2 + 0.4):
            diagram.shift(UP * ((-config.frame_height / 2 + 0.4) - diagram.get_bottom()[1]))
        if diagram.get_top()[1] > (config.frame_height / 2 - 1.2):
            diagram.shift(DOWN * (diagram.get_top()[1] - (config.frame_height / 2 - 1.2)))

        self.play(FadeIn(header), FadeIn(box_manimml), FadeIn(label_manimml))
        self.pause()
        self.play(FadeIn(modules, shift=UP), run_time=0.8)
        self.pause()
        self.play(GrowArrow(arrow_down), FadeIn(manim_box), FadeIn(manim_label), run_time=0.8)

        self.slide_break()

        highlight = SurroundingRectangle(nn, color=MANIM_BLUE, buff=0.10)
        self.play(Create(highlight), run_time=0.7)

        self.slide_break()

        self.fadeout_and_remove(header, diagram, highlight)
        self.slide_break()

    def _arch_module_box(self, title, bullets, w, h, color):
        box = RoundedRectangle(width=w, height=h, corner_radius=0.2, color=color)
        box.set_fill(color, opacity=0.12)

        t = Text(title, font_size=22, color=color, weight=BOLD)
        t.move_to(box.get_top() + DOWN * 0.35)

        bullet_group = VGroup(*[Text(f"• {b}", font_size=17, color=WHITE) for b in bullets]).arrange(
            DOWN, aligned_edge=LEFT, buff=0.14
        )
        bullet_group.move_to(box.get_center() + DOWN * 0.18).align_to(box, LEFT).shift(RIGHT * 0.30)

        return VGroup(box, t, bullet_group)


    def vergleich_pytorch(self):
        header = self.create_header("Feed-Forward Netzwerk")
        self.play(FadeIn(header))
        self.pause()

        pt_lines = VGroup(
            Text("class ExampleNeuralNetwork(nn.Module):", font_size=16),
            Text("def init(self):", font_size=16).shift(RIGHT * 1.5),
            Text("   super(ExampleNeuralNetwork, self).init()", font_size=16).shift(RIGHT * 2),
            Text("   self.fc1 = nn.Linear(3, 5)", font_size=16).shift(RIGHT * 20),
            Text("   self.fc2 = nn.Linear(5,4)", font_size=16).shift(RIGHT * 2),
            Text("   self.fc3 = nn.Linear(4,2)", font_size=16).shift(RIGHT * 2),
            Text(
                "])",
                font_size=16,
            ),
        ).next_to(header, DOWN, buff=1.2).arrange(DOWN, aligned_edge=LEFT, buff=0.1, center=False)
        pt_box = SurroundingRectangle(pt_lines, color=WHITE, buff=0.2)
        pt_group = VGroup(pt_box, pt_lines).to_edge(LEFT, buff=0.5)
        pt_text = Text("PyTorch Beispiel", color=ORANGE, font_size=20).next_to(pt_box.get_top(), UP, buff=0.2)
        pt_group += pt_text
        self.play(FadeIn(pt_group))
        self.pause()

        code_lines = VGroup(
            Text("nn = NeuralNetwork([", font_size=16),
            Text("    FeedForwardLayer(num_nodes=3),", font_size=16),
            Text("    FeedForwardLayer(num_nodes=5),", font_size=16),
            Text("    FeedForwardLayer(num_nodes=4),", font_size=16),
            Text("    FeedForwardLayer(num_nodes=2),", font_size=16),
            Text(
                "])",
                font_size=16,
            ),
        ).next_to(header, DOWN, buff=1.2).arrange(DOWN, aligned_edge=LEFT, buff=0.1, center=False)
        code_box = SurroundingRectangle(code_lines, color=WHITE, buff=0.2)
        code_group = VGroup(code_box, code_lines).to_edge(RIGHT, buff=0.5)
        code_text = Text("Manim-ML Beispiel", color=ORANGE, font_size=20).next_to(code_box.get_top(), UP, buff=0.2)
        code_group += code_text
        self.play(FadeIn(code_group))
        self.pause()
        nn = NeuralNetwork(
            [
                FeedForwardLayer(num_nodes=3, node_radius=0.16, node_spacing=0.6),
                FeedForwardLayer(num_nodes=5, node_radius=0.16, node_spacing=0.6),
                FeedForwardLayer(num_nodes=4, node_radius=0.16, node_spacing=0.6),
                FeedForwardLayer(num_nodes=2, node_radius=0.16, node_spacing=0.6),
            ],
            layer_spacing=1.2,
            edge_width=3,
        ).move_to(DOWN*2)
        nn.all_layers.scale(1.25)
        mlp_text = Text("Multi-Layer-Perceptron Beispiel", color=ORANGE, font_size=16).next_to(nn.get_bottom(), DOWN, buff=0.2)

        self.play(FadeIn(nn), FadeIn(mlp_text))
        self.slide_break()
        self.fadeout_and_remove(header, code_group, nn, pt_group, mlp_text)
        self.slide_break()

    def code_example(self):
        header = self.create_header("MLP Beispiel")
        self.play(FadeIn(header))
        self.pause()
        code_lines = [
            "from manim import *",
            "from manim_ml.neural_network import (",
            "    NeuralNetwork,",
            "    FeedForwardLayer",
            ")",
            "class MLPExample(Scene):",
            "    def construct(self):",
            "        nn = NeuralNetwork(",
            "["
                "FeedForwardLayer(num_nodes=3, node_radius=0.16, node_spacing=0.6),",
               " FeedForwardLayer(num_nodes=5, node_radius=0.16, node_spacing=0.6),",
                "FeedForwardLayer(num_nodes=4, node_radius=0.16, node_spacing=0.6),",
                "FeedForwardLayer(num_nodes=2, node_radius=0.16, node_spacing=0.6),",
            "]",
            "layer_spacing=1.2,",
            "edge_width=3,",
            ")",
            "nn.all_layers.scale(1.25)",
            "        self.add(nn)",
            "        self.play(",
            "            nn.make_forward_pass_animation()",
            "        )",
        ]
        code_text = VGroup(
            *[
                Text(line if line else " ", font_size=14, color=WHITE)
                for line in code_lines
            ]
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.05)
        code_box = SurroundingRectangle(code_text, color=GRAY, buff=0.2)
        code_box.set_fill(BLACK, opacity=0.5)
        code_group = VGroup(code_box, code_text).next_to(header, DOWN, buff=0.4).to_edge(LEFT)
        self.play(FadeIn(code_group))
        self.slide_break()
        render_title = Text("Rendering:", font_size=20, color=GRAY)
        render_cmd = Text(
            "manim -pqh mlp_example.py MLPExample", font_size=18, color=MANIM_BLUE
        )
        render_group = VGroup(render_title, render_cmd).arrange(DOWN, buff=0.15)
        render_group.to_corner(DR, buff=0.5).to_edge(LEFT)
        self.play(FadeIn(render_group))
        self.slide_break()
        nn = NeuralNetwork(
            [
                FeedForwardLayer(num_nodes=3, node_radius=0.16, node_spacing=0.6),
                FeedForwardLayer(num_nodes=5, node_radius=0.16, node_spacing=0.6),
                FeedForwardLayer(num_nodes=4, node_radius=0.16, node_spacing=0.6),
                FeedForwardLayer(num_nodes=2, node_radius=0.16, node_spacing=0.6),
            ],
            layer_spacing=1.2,
            edge_width=3,
        ).next_to(header, DOWN, buff=1.5).to_edge(RIGHT, buff=1.5)
        nn.all_layers.scale(1.25)
        self.play(FadeIn(nn))
        self.play(nn.make_forward_pass_animation())
        hint = Text(
            "nn.make_forward_pass_animation()", font_size=22, color=HIGHLIGHT_COLOR
        ).to_corner(DR, buff=0.5)
        self.pause()
        self.play(FadeIn(hint))
        self.pause()
        self.fadeout_and_remove(header, code_group, render_group, hint, nn)
        self.slide_break()

    def datenfluss(self):
        header = self.create_header("Datenfluss")
        self.play(FadeIn(header))
        self.slide_break()

        call = Circle(color=WHITE, fill_opacity=0.6, radius=0.8).move_to(6*LEFT)
        forward_pass = Circle(color=WHITE, fill_opacity=0.6, radius=0.8)
        animation_group_1 = Square(color=WHITE, side_length=1.5)
        succession = Square(color=WHITE, side_length=1.5)

        arrow = Arrow(start=LEFT, end=RIGHT, color=GOLD).scale(1.7)
        arrow_fp_ag = Arrow(start=LEFT, end=RIGHT, color=GOLD).scale(1.7)
        arrow_ag_s = Arrow(start=LEFT, end=RIGHT, color=GOLD).scale(1.7)

        call_text = Text("Function Call ()", font_size=20)
        forward_pass_text = Text("Make Forward Pass Animation \n(Layer Data)", font_size=24, should_center=True)
        arrow_text = Text("Layer Data", font_size=20)
        animation_group_text_1 = Text("Animation Group", font_size=20)
        arrow_fp_ag_text = Text("layer forward pass \n connection input", font_size=18)
        succession_text = Text("Succession", font_size=20)
        arrow_ag_s_text = Text("all animations", font_size=20)

        arrow.next_to(call, RIGHT, buff=0.0)
        forward_pass.next_to(arrow, RIGHT, buff=0.0)

        call_text.next_to(call, UP)
        arrow_text.next_to(arrow, UP)
        forward_pass_text.next_to(forward_pass, UP)

        arrow_fp_ag.next_to(forward_pass.get_right(), RIGHT, buff=0.0)
        animation_group_1.next_to(arrow_fp_ag, RIGHT, buff=0.0)
        arrow_ag_s.next_to(animation_group_1.get_right(), RIGHT, buff=0.0)
        succession.next_to(arrow_ag_s, RIGHT, buff=0.0)

        arrow_fp_ag_text.next_to(arrow_fp_ag, UP)
        animation_group_text_1.next_to(animation_group_1, UP)
        arrow_ag_s_text.next_to(arrow_ag_s, UP)
        succession_text.next_to(succession, UP)

        grp_call = VGroup(call, call_text)
        grp_forwardpass = VGroup(arrow, arrow_text, forward_pass, forward_pass_text)
        grp_rest = VGroup(arrow_fp_ag, arrow_fp_ag_text, animation_group_1, animation_group_text_1,
                        arrow_ag_s, arrow_ag_s_text, succession, succession_text)

        self.play(FadeIn(grp_call))
        self.slide_break()

        self.play(FadeIn(grp_forwardpass))
        self.slide_break()

        self.play(FadeIn(grp_rest))
        self.slide_break()
        self.fadeout_and_remove(grp_call, grp_forwardpass, grp_rest)
        
        self.slide_break()
        
        start = Circle(color=WHITE, radius=1.3).move_to(5*LEFT)
        start_text = Text("before layer {} \n current layer {} \n after layer{}", font_size=20)
        start_center_text = Text("Make Forward \n Pass Animation", font_size=20)

        start_text.next_to(start, UP)
        start_center_text.next_to(start.get_left())

        layer_check = Square(color=WHITE, side_length=1.2)
        layer_check_text = Text("Layer Check", font_size=20)

        arrow_connective = Arrow(start=LEFT, end=RIGHT, color=GOLD, tip_shape=ArrowSquareTip)
        arrow_connective_text = Text("Connective Layer \n Instanz?", font_size=18)

        arrow_possitive_connective = Arrow(start=LEFT, end=RIGHT, color=GOLD)
        arrow_possitive_connective_text = Text("y", font_size=18)

        arrow_negative_connective = Arrow(start=config.top, end=DOWN, color=GOLD).scale(0.3)
        arrow_negative_connective_text = Text("n", font_size=18)

        arrow_connective.next_to(start.get_right(), RIGHT, buff=0.0)
        arrow_connective_text.next_to(arrow_connective.get_right(), UP)

        arrow_possitive_connective.next_to(arrow_connective.get_right(), RIGHT, buff=0.0)
        arrow_possitive_connective_text.next_to(arrow_possitive_connective, DOWN, buff=0.0)

        arrow_negative_connective.next_to(arrow_connective.get_right(), DOWN, buff=0.0)
        arrow_negative_connective_text.next_to(arrow_negative_connective, LEFT, buff=0.0)

        layer_check.next_to(arrow_possitive_connective.get_right(), RIGHT, buff=0.0)
        layer_check_text.next_to(layer_check, UP, buff=0.1)

        current_layer = Circle(color=WHITE)
        current_layer.next_to(arrow_negative_connective.get_end(), DOWN, buff=0.0)

        animation_group_2 = Square(color=WHITE, side_length=1.2)
        layer_existence_check_text = Text("layer in \n layer args?", font_size=18)
        layer_existence_check_text.next_to(current_layer.get_left(), RIGHT, buff=0.1)

        arrow_layer_animation = Arrow(start=LEFT, end=RIGHT, color=GOLD)
        arrow_layer_animation.next_to(layer_check.get_right(), RIGHT, buff=0.0)

        animation_group_2.next_to(arrow_layer_animation.get_right(), RIGHT, buff=0.0)

        arrow_layer_animation_text = Text("Current \n Layer", font_size=16)
        animation_group_text_2 = Text("Animation Group ()", font_size=20)

        arrow_layer_animation_text.next_to(arrow_layer_animation, UP, buff=0.0)
        animation_group_text_2.next_to(animation_group_2, UP, buff=0.1)

        arrow_current_animation = Arrow(start=current_layer.get_right(), end=animation_group_2.get_left(), color=GOLD).scale(1.15)
        arrow_current_animation_text = Text("Current layer", font_size=20)
        arrow_current_animation_text.next_to(arrow_current_animation, LEFT, buff=-1.5)

        grp_start = VGroup(start, start_text, start_center_text)
        grp_connective = VGroup(arrow_connective, arrow_connective_text,
                                arrow_possitive_connective, arrow_possitive_connective_text,
                                arrow_negative_connective, arrow_negative_connective_text)
        grp_layercheck = VGroup(layer_check, layer_check_text, arrow_layer_animation, arrow_layer_animation_text,
                                animation_group_2, animation_group_text_2)
        grp_current = VGroup(current_layer, layer_existence_check_text, arrow_current_animation, arrow_current_animation_text)

        self.play(FadeIn(grp_start))
        self.slide_break()

        self.play(FadeIn(grp_connective))
        self.slide_break()

        self.play(FadeIn(grp_layercheck))
        self.slide_break()

        self.play(FadeIn(grp_current))
        self.slide_break()

        self.fadeout_and_remove(header, grp_current, grp_connective, grp_layercheck, grp_start)
        self.slide_break()


    def features(self):
        header = self.create_header("Weitere Features")
        self.play(FadeIn(header))
        self.pause()
        features = VGroup(
            Text("[+] Convolutional Layer", font_size=24, color=GREEN),
            Text("[+] Max Pooling Layer", font_size=24, color=GREEN),
            Text("[+] Image Layer (Eingabebilder)", font_size=24, color=GREEN),
            Text("[+] Aktivierungsfunktionen (ReLU, Sigmoid)", font_size=24, color=GREEN),
            Text("[+] Dropout Animation", font_size=24, color=GREEN),
            Text("[+] 3D-Darstellung (ThreeDScene)", font_size=24, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25, center=False).next_to(header, DOWN, buff=0.7).to_edge(LEFT)
        self.play(FadeIn(features))
        self.pause()
        
        cnn = NeuralNetwork(
            [
                Convolutional2DLayer(1, 7, filter_spacing=0.32),
                Convolutional2DLayer(1, 5, 3, filter_spacing=0.32, activation_function="ReLU"),
                FeedForwardLayer(3, activation_function="Sigmoid"),
            ],
            layer_spacing=1.2,
            edge_width=3,
        ).move_to(DOWN*2).to_edge(RIGHT, buff=2)
        cnn.all_layers.scale(1.25)
        cnn_box = SurroundingRectangle(cnn, color=ORANGE)
        cnn_group = VGroup(cnn_box).to_edge(RIGHT, buff=0.5)
        cnn_text = Text("CNN + Aktivierungsfunktionen Beispiel", color=ORANGE, font_size=20).next_to(cnn_box.get_top(), UP, buff=0.2)
        cnn_group += cnn_text
        self.play(FadeIn(cnn_group))
        self.add(cnn) 
        self.play(
            cnn.make_forward_pass_animation()
        )
        self.pause()

        self.fadeout_and_remove(header, features, cnn, cnn_group)
        self.slide_break()
    
    def summary(self):
        header = self.create_header("Zusammenfassung")
        self.play(FadeIn(header))
        self.pause()
        takeaways = VGroup(
            Text(
                "[+]  ManimML macht ML-Visualisierung einfach",
                font_size=26,
                color=GREEN,
            ),
            Text(
                "[+]  PyTorch-ähnliche Syntax für schnellen Einstieg",
                font_size=26,
                color=GREEN,
            ),
            Text("[+]  Basiert auf Manim Community Library", font_size=26, color=GREEN),
            Text(
                "[+]  Open Source (MIT) und aktiv entwickelt", font_size=26, color=GREEN
            ),
            Text(
                "[-]  Bibliothek ist nicht mehr aktuell, daher keine Kompatibilität", font_size=26, color=RED
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3, center=False).next_to(header, DOWN, buff=0.5)
        self.play(FadeIn(takeaways))
        self.slide_break()
        links_title = Text("Links:", font_size=22, color=GRAY, weight=BOLD)
        links = VGroup(
            Text("GitHub: github.com/helblazer811/ManimML", font_size=18),
            Text("Paper:  arXiv:2306.17108", font_size=18),
            Text(
                "Install: pip install manim==0.18.0 manim_ml==0.0.24",
                font_size=18,
                color=MANIM_BLUE,
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        links_group = VGroup(links_title, links).arrange(
            DOWN, aligned_edge=LEFT, buff=0.2
        )
        links_group.to_corner(DL, buff=0.5)
        self.play(FadeIn(links_group))
        self.pause()
        self.play(FadeOut(VGroup(header, takeaways, links_group)))
        self.slide_break()
    
    def end(self):
        thanks = Text(
            "Vielen Dank!", font_size=48, color=HIGHLIGHT_COLOR, weight=BOLD
        ).to_edge(RIGHT, buff=1.5)
        self.play(Write(thanks, run_time=1.5))
        thanks.move_to(ORIGIN)
        self.pause()
        hint_presentation = Text(
            "Präsentation: https://github.com/studycro/manim-ml-presentation", font_size=22, color=HIGHLIGHT_COLOR
        ).to_corner(DL, buff=0.5)
        self.play(FadeIn(hint_presentation))
        self.pause()
        self.fadeout_and_remove(thanks, hint_presentation)
        self.slide_break()

    def create_header(self, text):
        header = Text(text, font_size=48, color=TITLE_COLOR, weight=BOLD)
        underline = Line(
            header.get_left() + DOWN * 0.3,
            header.get_right() + DOWN * 0.3,
            color=TITLE_COLOR,
        )
        group = VGroup(header, underline)
        group.to_edge(UP, buff=0.4)
        return group

    def create_info_box(self, title, subtitle, description, color=WHITE):
        box = Rectangle(width=3.8, height=2.2, color=color)
        box.set_fill(color, opacity=0.1)
        title_text = Text(title, font_size=22, color=color, weight=BOLD)
        subtitle_text = Text(subtitle, font_size=14, color=GRAY)
        desc_text = Text(description, font_size=13, color=WHITE)
        content = VGroup(title_text, subtitle_text, desc_text).arrange(DOWN, buff=0.15)
        content.move_to(box.get_center())
        return VGroup(box, content)
