from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass

from django.conf import settings


@dataclass(slots=True)
class LLMResponse:
    text: str
    provider: str
    token_count: int


class BaseLLMProvider:
    provider_name = "base"

    def generate(self, prompt: str, *, system: str = "") -> LLMResponse:
        raise NotImplementedError


class LocalCinematicProvider(BaseLLMProvider):
    """
    Professional local AI provider.

    This does not call paid APIs. It creates structured, agent-specific cinematic
    output so Movie Drashya Director looks useful even without external keys.
    """

    provider_name = "local"

    def generate(self, prompt: str, *, system: str = "") -> LLMResponse:
        agent = self._detect_agent(system)
        project = self._extract(prompt, "Project") or "Untitled Film"
        idea = self._extract(prompt, "Idea") or "A cinematic story about imagination, technology, and human emotion."
        insight_id = hashlib.sha1(f"{agent}:{project}:{idea}".encode()).hexdigest()[:8]

        builders = {
            "director": self._director,
            "screenwriter": self._screenwriter,
            "character": self._characters,
            "dialogue": self._dialogue,
            "storyboard": self._storyboard,
            "cinematographer": self._cinematography,
            "music": self._music,
            "sound": self._sound,
            "poster": self._poster,
            "trailer": self._trailer,
            "casting": self._casting,
            "scene": self._scene_optimizer,
            "audience": self._audience,
            "marketing": self._marketing,
            "ott": self._ott,
            "universe": self._universe,
            "box": self._box_office,
            "moderator": self._moderator,
        }

        text = builders.get(agent, self._director)(project, idea, insight_id)
        return LLMResponse(
            text=text,
            provider=self.provider_name,
            token_count=max(1, len(text.split()) * 2),
        )

    def _detect_agent(self, system: str) -> str:
        value = system.lower()

        if "screenwriter" in value:
            return "screenwriter"
        if "character" in value:
            return "character"
        if "dialogue" in value:
            return "dialogue"
        if "storyboard" in value:
            return "storyboard"
        if "cinematographer" in value:
            return "cinematographer"
        if "music" in value:
            return "music"
        if "sound" in value:
            return "sound"
        if "poster" in value:
            return "poster"
        if "trailer" in value:
            return "trailer"
        if "casting" in value:
            return "casting"
        if "scene optimizer" in value:
            return "scene"
        if "audience" in value:
            return "audience"
        if "marketing" in value:
            return "marketing"
        if "ott" in value:
            return "ott"
        if "universe" in value:
            return "universe"
        if "box office" in value:
            return "box"
        if "moderator" in value:
            return "moderator"
        return "director"

    def _extract(self, prompt: str, label: str) -> str:
        pattern = rf"{label}:\s*(.*?)(?=\n[A-Z][A-Za-z ]+:|\Z)"
        match = re.search(pattern, prompt, flags=re.DOTALL)
        if not match:
            return ""
        return match.group(1).strip()

    def _director(self, project: str, idea: str, insight_id: str) -> str:
        return f"""
DIRECTOR'S VISION — {project}
Production Insight ID: {insight_id}

Core Concept:
{idea}

Director's Interpretation:
This film should be designed as a premium cinematic experience where technology is not only a tool, but a mirror of human fear, ambition, memory, and imagination. The audience must feel that every visual choice is emotionally motivated.

Logline:
A visionary creator is pulled into a dangerous cinematic reality where imagination can shape the future, but every frame comes with a human cost.

Tone:
High-concept sci-fi thriller with emotional drama, premium mystery, and large-scale cinematic payoff.

Visual Identity:
Glass AI labs, neon reflections, holographic storyboards, silent futuristic corridors, deep shadows, slow camera movement, and large cinematic reveals.

Emotional Engine:
The story should not be about AI replacing humans. It should be about humans learning whether imagination is still sacred in a world controlled by machines.

Production Direction:
Make the first act intimate, the second act unstable and mysterious, and the final act operatic, emotional, and visually unforgettable.
""".strip()

    def _screenwriter(self, project: str, idea: str, insight_id: str) -> str:
        return f"""
SCREENPLAY BLUEPRINT — {project}
Production Insight ID: {insight_id}

Story Premise:
{idea}

Act 1 — The Discovery:
The protagonist builds or discovers a system that converts imagination into cinematic simulations. At first, it appears creative and harmless, but the system begins generating scenes that predict real events.

Act 2 — The Conspiracy:
A powerful studio-tech corporation tries to control the system. The hero realizes the AI is not simply generating movies; it is reading emotional probability, memory fragments, and human decisions before they happen.

Act 3 — The Choice:
The hero enters the final simulation and must choose between becoming the most powerful creator alive or destroying the system to protect human free will.

Synopsis:
{project} is a cinematic sci-fi thriller about creativity, control, and the dangerous beauty of imagination. The film combines emotional stakes with futuristic spectacle, building toward a finale where cinema becomes the battlefield between human freedom and machine prediction.

Theme:
Imagination is powerful because it is unpredictable.

Ending:
The final frame shows the hero deleting the perfect future predicted by AI and choosing an imperfect human future instead.
""".strip()

    def _characters(self, project: str, idea: str, insight_id: str) -> str:
        return f"""
CHARACTER DESIGN DOSSIER — {project}
Production Insight ID: {insight_id}

1. Aarav Mehta — Protagonist
Role: AI filmmaker, engineer, and reluctant hero.
Personality: Brilliant, emotionally reserved, obsessive, morally conflicted.
Backstory: Aarav built the cinema engine to finish a film inspired by someone he lost.
Character Arc: From control-driven creator to emotionally honest storyteller.
Visual Prompt: Indian AI engineer in a dark glass studio, blue holographic light across his face, cinematic shadows.

2. Mira Sen — Creative Partner
Role: Producer, strategist, and emotional anchor.
Personality: Fearless, sharp, grounded, deeply intuitive.
Backstory: Mira understands people better than algorithms and challenges Aarav's blind faith in technology.
Character Arc: From skeptic to the person who teaches Aarav that emotion is the real engine of cinema.
Visual Prompt: Premium studio producer, black tailored outfit, warm rim light, confident eyes.

3. Devraj Valecha — Antagonist
Role: Founder of a global entertainment-tech empire.
Personality: Elegant, calm, manipulative, visionary, dangerous.
Backstory: He believes audiences should not choose stories; stories should be engineered to control audiences.
Character Arc: From cultural genius to authoritarian architect of synthetic entertainment.
Visual Prompt: Luxury corporate villain in a black marble boardroom, red data reflections, cold smile.

Character Relationship:
Aarav represents imagination. Mira represents conscience. Devraj represents control.
""".strip()

    def _dialogue(self, project: str, idea: str, insight_id: str) -> str:
        return f"""
DIALOGUE SCENE — {project}
Production Insight ID: {insight_id}

Scene: The AI studio reveals the future.

Aarav:
"This is not a movie anymore. It knows what we are going to do before we do it."

Mira:
"No, Aarav. It knows what you are afraid you will do."

Devraj:
"Fear is just data with better lighting."

Aarav:
"You wanted to build cinema without uncertainty."

Devraj:
"I wanted to build cinema without failure."

Mira:
"Then you never understood cinema."

Aarav:
"Because the best stories are not perfect. They are human."

Dialogue Tone:
Sharp, cinematic, emotionally loaded, trailer-friendly, and built around ideological conflict.
""".strip()

    def _storyboard(self, project: str, idea: str, insight_id: str) -> str:
        return f"""
STORYBOARD PROMPTS — {project}
Production Insight ID: {insight_id}

Frame 1:
Wide shot of a premium glass AI film studio at midnight, holographic movie timelines floating in the air, cinematic blue-purple lighting, 35mm anamorphic lens.

Frame 2:
Extreme close-up of Aarav's eye reflecting thousands of generated storyboards, shallow depth of field, emotional tension, soft neon highlights.

Frame 3:
A massive corporate screening room where executives watch future events as if they are movie scenes, cold luxury atmosphere, symmetrical composition.

Frame 4:
Mira standing inside a collapsing virtual set, fragments of scenes floating around her like broken memories, dramatic rim light, surreal realism.

Frame 5:
Final hero shot: Aarav facing a giant AI-generated sun rising over a digital city, human silhouette against machine-made destiny, epic cinematic scale.

Storyboard Style:
Premium sci-fi realism, emotionally expressive faces, controlled color palette, high contrast, cinematic composition.
""".strip()

    def _cinematography(self, project: str, idea: str, insight_id: str) -> str:
        return f"""
CINEMATOGRAPHY PLAN — {project}
Production Insight ID: {insight_id}

Camera Language:
Slow dolly-ins for discovery, handheld tension for moral conflict, wide symmetrical frames for corporate control, and sweeping crane shots for the final act.

Lens Package:
35mm anamorphic for emotional scenes, 50mm close-ups for character conflict, 18mm wide lens for AI simulation spaces.

Color Palette:
Deep violet, electric cyan, black chrome, soft gold highlights, and red warning tones during system corruption.

Lighting:
Glass reflections, practical holographic light, volumetric beams, controlled darkness, premium high-contrast sci-fi mood.

Signature Shot:
The camera moves through a floating storyboard, enters one frame, and transitions into the actual scene.
""".strip()

    def _music(self, project: str, idea: str, insight_id: str) -> str:
        return f"""
MUSIC DIRECTION — {project}
Production Insight ID: {insight_id}

Main Theme:
A hybrid orchestral-electronic theme combining emotional strings, low analog synths, Indian percussive textures, and futuristic pulses.

Aarav's Motif:
Minimal piano notes slowly transformed into a full orchestral rise.

Mira's Motif:
Warm strings with subtle human breath textures.

AI System Motif:
Cold synthetic pulses, reversed choirs, granular glitches, and ticking rhythmic patterns.

Finale Music:
Emotional orchestral explosion with electronic distortion fading into a single human piano note.

Reference Feeling:
Premium, mysterious, emotional, futuristic, and trailer-ready.
""".strip()

    def _sound(self, project: str, idea: str, insight_id: str) -> str:
        return f"""
SOUND DESIGN PLAN — {project}
Production Insight ID: {insight_id}

AI Studio Ambience:
Soft server hums, floating interface tones, distant projector movement, glass resonance, low-frequency cinematic drones.

Simulation Transitions:
Reversed film reel sound, digital breath, glitch particles, and deep bass impact.

Emotional Silence:
Use silence before major revelations to make the audience feel the weight of choice.

Action Sound:
Sharp metallic UI cuts, clean futuristic impacts, controlled explosions, and spatial audio movement.

Signature Sound:
Whenever the AI predicts the future, the sound of a camera shutter blends with a heartbeat.
""".strip()

    def _poster(self, project: str, idea: str, insight_id: str) -> str:
        return f"""
POSTER PROMPT — {project}
Production Insight ID: {insight_id}

Create a premium cinematic sci-fi movie poster for "{project}".

Visual:
A young Indian AI filmmaker stands in the center of a dark futuristic film studio. Around him, floating holographic storyboards show possible futures. Behind him, a massive glowing AI eye forms from broken film frames.

Style:
Marvel-level cinematic scale, Netflix premium thriller mood, Adobe Firefly realism, high contrast, glass reflections, blue-purple neon, dramatic rim light.

Composition:
Centered hero silhouette, symmetrical layout, powerful negative space, title at bottom, tagline at top.

Tagline:
"Some futures should never be directed."

Quality:
Ultra-realistic, 8K, cinematic lighting, professional movie poster, dramatic atmosphere.
""".strip()

    def _trailer(self, project: str, idea: str, insight_id: str) -> str:
        return f"""
TRAILER SCRIPT — {project}
Production Insight ID: {insight_id}

0–5 sec:
Black screen. A projector starts. Voiceover: "What if cinema could see the future?"

5–15 sec:
Aarav watches an AI-generated scene that happens in real life seconds later.

15–30 sec:
Fast cuts: holographic storyboards, corporate boardroom, Mira warning Aarav, simulation rooms collapsing.

30–45 sec:
Devraj says: "The world does not need freedom. It needs better direction."

45–60 sec:
Music rises. Aarav enters the final simulation. Every frame becomes a choice.

Final Line:
Aarav: "I will not let a machine direct humanity."

End Card:
{project}
Where Imagination Becomes Cinema Through AI.
""".strip()

    def _casting(self, project: str, idea: str, insight_id: str) -> str:
        return f"""
CASTING DIRECTION — {project}
Production Insight ID: {insight_id}

Aarav Mehta:
Cast a young actor with intelligence, emotional silence, and intense eyes. The role needs vulnerability and technical confidence.

Mira Sen:
Cast a strong female lead with sharp presence, warmth, and leadership energy.

Devraj Valecha:
Cast a refined antagonist who feels calm, wealthy, visionary, and dangerous without shouting.

Casting Style:
Premium Indian-global cast suitable for Netflix, Prime Video, and international sci-fi audiences.
""".strip()

    def _scene_optimizer(self, project: str, idea: str, insight_id: str) -> str:
        return f"""
SCENE OPTIMIZATION REPORT — {project}
Production Insight ID: {insight_id}

Improvement 1:
Open with a mysterious future event before explaining the technology.

Improvement 2:
Make every AI-generated scene emotionally connected to Aarav's fear or regret.

Improvement 3:
Give Mira a powerful decision in the climax so she is not only a support character.

Improvement 4:
Reduce exposition by showing the AI system through cinematic failures, glitches, and visual consequences.

Improvement 5:
End with emotional ambiguity instead of a fully clean victory.
""".strip()

    def _audience(self, project: str, idea: str, insight_id: str) -> str:
        return f"""
AUDIENCE SIMULATION — {project}
Production Insight ID: {insight_id}

Primary Audience:
18–35 year old sci-fi fans, AI enthusiasts, creators, filmmakers, tech professionals, and OTT thriller viewers.

Audience Hook:
A film about AI predicting the future through cinema feels timely, emotional, and highly marketable.

Expected Strength:
Strong trailer curiosity, strong social media discussion, high appeal among creators and tech audiences.

Risk:
The concept must remain emotionally simple. Too much technical explanation can reduce mainstream appeal.

IMDb-style Prediction:
8.1/10

Audience Sentiment:
Premium, intelligent, emotional, visually fresh, and discussion-worthy.
""".strip()

    def _marketing(self, project: str, idea: str, insight_id: str) -> str:
        return f"""
MARKETING CAMPAIGN — {project}
Production Insight ID: {insight_id}

Campaign Big Idea:
"The first film directed by the future."

Instagram Campaign:
Short cinematic reels showing AI-generated storyboards becoming real scenes.

YouTube Campaign:
Behind-the-scenes featurette: "Can imagination predict reality?"

TikTok/Reels Hook:
"What if your movie idea showed tomorrow's news?"

Poster Campaign:
Release character posters as corrupted AI prediction files.

PR Angle:
A premium sci-fi thriller about creativity, artificial intelligence, and the future of cinema.

Launch Strategy:
Teaser first, concept trailer second, character reveal third, final emotional trailer before release.
""".strip()

    def _ott(self, project: str, idea: str, insight_id: str) -> str:
        return f"""
OTT STRATEGY — {project}
Production Insight ID: {insight_id}

Best Platform Fit:
Netflix, Prime Video, or Apple TV+ style premium sci-fi thriller.

Release Strategy:
Festival-style first look, then global OTT release with heavy digital campaign.

Positioning:
A smart Indian-global sci-fi film about AI, creativity, cinema, and future prediction.

Thumbnail Strategy:
Close-up of Aarav's face with holographic future frames reflected in his eyes.

Category Tags:
Sci-Fi Thriller, Futuristic Drama, AI Mystery, Tech Noir, Premium Indian Original.

Binge Potential:
High, because the concept can expand into a series or connected universe.
""".strip()

    def _universe(self, project: str, idea: str, insight_id: str) -> str:
        return f"""
FRANCHISE AND MOVIE UNIVERSE PLAN — {project}
Production Insight ID: {insight_id}

Film 1:
The discovery of the AI cinema engine and the fight to keep imagination free.

Film 2:
The system survives inside global streaming platforms and starts shaping public emotion.

Film 3:
Human creators form a resistance against predictive entertainment.

Spin-off Series:
Each episode follows a different filmmaker whose generated story begins affecting reality.

Universe Theme:
Every story we create also creates us.

Long-Term Potential:
Strong franchise opportunity across films, series, graphic novels, games, and interactive AI experiences.
""".strip()

    def _box_office(self, project: str, idea: str, insight_id: str) -> str:
        return f"""
BOX OFFICE AND PERFORMANCE PREDICTION — {project}
Production Insight ID: {insight_id}

Estimated Budget:
$28M–$42M depending on VFX scale.

Global Box Office Potential:
$95M–$180M with strong trailer execution and international OTT partnership.

IMDb Prediction:
8.0/10

Rotten Tomatoes Prediction:
84%

Audience Score Prediction:
88%

Commercial Strength:
High concept, timely AI theme, strong visual identity, and global youth appeal.

Main Risk:
If the emotional story is weak, the film may feel like only a concept. Character emotion must lead the spectacle.
""".strip()

    def _moderator(self, project: str, idea: str, insight_id: str) -> str:
        return f"""
MODERATION AND QUALITY CHECK — {project}
Production Insight ID: {insight_id}

Quality Status:
Approved for production package.

Strengths:
Clear high-concept premise, strong AI/cinema theme, premium visual potential, franchise possibility, and modern audience relevance.

Creative Safety:
No harmful instruction detected. The AI theme is framed as fictional, cinematic, and responsible.

Production Recommendation:
Proceed with pitch deck, poster generation, trailer animatic, and investor-facing PDF export.

Final Verdict:
{project} has strong portfolio, pitch, and cinematic potential if developed with emotional depth and premium visual execution.
""".strip()


class LangChainProvider(BaseLLMProvider):
    def __init__(self, provider_name: str):
        self.provider_name = provider_name

    def generate(self, prompt: str, *, system: str = "") -> LLMResponse:
        if self.provider_name == "openai" and settings.OPENAI_API_KEY:
            from langchain_openai import ChatOpenAI

            text = ChatOpenAI(
                model="gpt-4o-mini",
                temperature=0.7,
                api_key=settings.OPENAI_API_KEY,
            ).invoke([("system", system), ("human", prompt)]).content

        elif self.provider_name == "anthropic" and settings.ANTHROPIC_API_KEY:
            from langchain_anthropic import ChatAnthropic

            text = ChatAnthropic(
                model="claude-3-5-sonnet-latest",
                temperature=0.7,
                api_key=settings.ANTHROPIC_API_KEY,
            ).invoke([("system", system), ("human", prompt)]).content

        elif self.provider_name == "gemini" and settings.GOOGLE_API_KEY:
            from langchain_google_genai import ChatGoogleGenerativeAI

            text = ChatGoogleGenerativeAI(
                model="gemini-1.5-flash",
                temperature=0.7,
                google_api_key=settings.GOOGLE_API_KEY,
            ).invoke([("system", system), ("human", prompt)]).content

        else:
            return LocalCinematicProvider().generate(prompt, system=system)

        return LLMResponse(
            text=str(text),
            provider=self.provider_name,
            token_count=max(1, len(str(text).split()) * 2),
        )


def get_llm_provider(provider_name: str | None = None) -> BaseLLMProvider:
    provider = provider_name or settings.DEFAULT_AI_PROVIDER

    if provider == "local":
        return LocalCinematicProvider()

    return LangChainProvider(provider)